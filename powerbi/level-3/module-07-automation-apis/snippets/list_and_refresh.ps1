<#
.SYNOPSIS
  Lab 7 Part B: connect, list workspaces, find "Meridian Analytics (Dev)",
  trigger a refresh of "Meridian Enterprise Model", poll refresh history until
  Completed or Failed, print the duration.

.DESCRIPTION
  Dry run (no sign-in, no network; prints every request it would send):
      .\list_and_refresh.ps1 -WhatIf

  Interactive (delegated) sign-in, your own account:
      .\list_and_refresh.ps1

  Service principal from Part A (secret from an environment variable, never typed into the script):
      $env:PBI_CLIENT_SECRET = '<from Key Vault or your password manager>'
      .\list_and_refresh.ps1 -ServicePrincipal -TenantId <guid> -ClientId <guid>

  First time only:  Install-Module MicrosoftPowerBIMgmt -Scope CurrentUser
  Works in Windows PowerShell 5.1 and PowerShell 7.

.NOTES
  Plain refresh on a shared-capacity (Pro) workspace counts toward the 8 refreshes per day.
  Only one refresh runs per model at a time; a second POST returns 400.
  Service principals may only use notifyOption NoNotification.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string] $WorkspaceName = 'Meridian Analytics (Dev)',
    [string] $DatasetName   = 'Meridian Enterprise Model',
    [switch] $ServicePrincipal,
    [string] $TenantId,
    [string] $ClientId,
    [int]    $PollSeconds    = 15,
    [int]    $TimeoutMinutes = 30
)

$ErrorActionPreference = 'Stop'
$dryRun = $WhatIfPreference   # true when -WhatIf was passed

# Placeholder IDs used only in dry-run output (same values as the Python snippets)
$sampleWorkspaceId = 'a1b2c3d4-0000-4000-8000-000000000007'
$sampleDatasetId   = 'd5e6f7a8-0000-4000-8000-00000000000d'

function Show-Request {
    param([string] $Method, [string] $RelativeUrl, [string] $Body)
    Write-Host ""
    Write-Host "$Method https://api.powerbi.com/v1.0/myorg/$RelativeUrl"
    Write-Host "Authorization: Bearer <token>"
    if ($Body) { Write-Host $Body }
}

# ---------------------------------------------------------------- 1. Connect
if ($dryRun) {
    Write-Host "DRY RUN (-WhatIf): nothing will be sent"
    if ($ServicePrincipal) {
        Write-Host "Would sign in as service principal $ClientId in tenant $TenantId (client-credentials flow)"
    } else {
        Write-Host "Would open a browser for interactive (delegated) sign-in"
    }
} else {
    Import-Module MicrosoftPowerBIMgmt
    if ($ServicePrincipal) {
        if (-not $env:PBI_CLIENT_SECRET) { throw 'Set $env:PBI_CLIENT_SECRET first (read it from Key Vault, do not paste it into the script).' }
        if (-not $TenantId -or -not $ClientId) { throw 'Pass -TenantId and -ClientId with -ServicePrincipal.' }
        $secure = ConvertTo-SecureString $env:PBI_CLIENT_SECRET -AsPlainText -Force
        $cred   = New-Object System.Management.Automation.PSCredential ($ClientId, $secure)
        Connect-PowerBIServiceAccount -ServicePrincipal -Credential $cred -Tenant $TenantId | Out-Null
        Write-Host "Signed in as service principal $ClientId"
    } else {
        $acct = Connect-PowerBIServiceAccount
        Write-Host "Signed in as $($acct.UserName)"
    }
}

# ---------------------------------------------------------------- 2. List workspaces
Show-Request -Method GET -RelativeUrl 'groups'
if ($dryRun) {
    Write-Host "  200 OK (dry-run)"
    $workspaces = @(
        [pscustomobject]@{ Name = 'Meridian Analytics (Dev)';  Id = $sampleWorkspaceId;                         IsOnDedicatedCapacity = $true },
        [pscustomobject]@{ Name = 'Meridian Analytics (Test)'; Id = 'a1b2c3d4-0000-4000-8000-000000000008'; IsOnDedicatedCapacity = $true },
        [pscustomobject]@{ Name = 'Meridian Analytics (Prod)'; Id = 'a1b2c3d4-0000-4000-8000-000000000009'; IsOnDedicatedCapacity = $true }
    )
} else {
    $workspaces = Get-PowerBIWorkspace          # add -Scope Organization if you are a Fabric admin
}
Write-Host ""
Write-Host "Workspaces visible to this identity:"
$workspaces | Select-Object Name, Id, IsOnDedicatedCapacity | Sort-Object Name | Format-Table -AutoSize | Out-String | Write-Host

# ---------------------------------------------------------------- 3. Find the Dev workspace and the model
$ws = $workspaces | Where-Object Name -eq $WorkspaceName | Select-Object -First 1
if (-not $ws) { throw "Workspace '$WorkspaceName' not found. Is this identity a member of it?" }

Show-Request -Method GET -RelativeUrl "groups/$($ws.Id)/datasets"
if ($dryRun) {
    Write-Host "  200 OK (dry-run)"
    $ds = [pscustomobject]@{ Name = $DatasetName; Id = $sampleDatasetId; IsRefreshable = $true }
} else {
    $ds = Get-PowerBIDataset -WorkspaceId $ws.Id | Where-Object Name -eq $DatasetName | Select-Object -First 1
    if (-not $ds) { throw "Semantic model '$DatasetName' not found in '$WorkspaceName'." }
}
Write-Host "Workspace : $($ws.Name)  $($ws.Id)"
Write-Host "Model     : $($ds.Name)  $($ds.Id)"

$refreshUrl = "groups/$($ws.Id)/datasets/$($ds.Id)/refreshes"

# ---------------------------------------------------------------- 4. Check nothing is already running
Show-Request -Method GET -RelativeUrl "$refreshUrl?`$top=1"
if ($dryRun) {
    Write-Host "  200 OK (dry-run) last status=Completed"
} else {
    $last = (Invoke-PowerBIRestMethod -Url "$refreshUrl?`$top=1" -Method Get | ConvertFrom-Json).value
    if ($last -and $last[0].status -eq 'Unknown') { throw 'A refresh is already running for this model; wait for it to finish.' }
}

# ---------------------------------------------------------------- 5. Trigger the refresh
$body = '{"notifyOption":"NoNotification"}'
Show-Request -Method POST -RelativeUrl $refreshUrl -Body $body
if ($PSCmdlet.ShouldProcess("$($ds.Name) in $($ws.Name)", 'Trigger refresh')) {
    Invoke-PowerBIRestMethod -Url $refreshUrl -Method Post -Body $body | Out-Null
    Write-Host "  202 Accepted"
} else {
    Write-Host "  202 Accepted (dry-run)"
}

# ---------------------------------------------------------------- 6. Poll refresh history
$deadline = (Get-Date).AddMinutes($TimeoutMinutes)
$simulated = @('Unknown', 'Unknown', 'Completed')   # dry-run sequence
$i = 0
do {
    if ($dryRun) {
        $entry = [pscustomobject]@{
            status      = $simulated[[Math]::Min($i, 2)]
            refreshType = 'ViaApi'
            startTime   = '2026-11-19T07:30:00Z'
            endTime     = if ($simulated[[Math]::Min($i, 2)] -eq 'Completed') { '2026-11-19T07:31:42Z' } else { $null }
            requestId   = 'f3a4b5c6-0000-4000-8000-00000000000f'
        }
        $i++
    } else {
        Start-Sleep -Seconds $PollSeconds
        if ((Get-Date) -gt $deadline) { throw "Timed out after $TimeoutMinutes minutes; the refresh is still running." }
        $entry = (Invoke-PowerBIRestMethod -Url "$refreshUrl?`$top=1" -Method Get | ConvertFrom-Json).value[0]
    }
    Show-Request -Method GET -RelativeUrl "$refreshUrl?`$top=1"
    Write-Host "  status=$($entry.status)"
} while ($entry.status -eq 'Unknown')      # Unknown = still running

# ---------------------------------------------------------------- 7. Report
$duration = [datetime]$entry.endTime - [datetime]$entry.startTime
Write-Host ""
Write-Host ("Refresh {0} ({1}); started {2}; duration {3:mm\:ss}" -f $entry.status, $entry.refreshType, $entry.startTime, $duration)
if ($entry.status -eq 'Failed') {
    Write-Host ($entry.serviceExceptionJson | Out-String)
    exit 1
}
if (-not $dryRun) { Disconnect-PowerBIServiceAccount }
