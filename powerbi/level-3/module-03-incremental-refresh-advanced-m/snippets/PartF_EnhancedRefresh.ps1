# Part F — enhanced refresh of specific Sales partitions, then poll until done.
# Requires: Install-Module MicrosoftPowerBIMgmt ; a workspace on Premium / PPU / Fabric capacity
# (enhanced refresh is a capacity feature); partition names copied from Tabular Editor.
# Set $DryRun = $true to print the request without sending it (no sign-in needed).

$DryRun      = $true
$WorkspaceId = "<workspace-guid>"      # Workspace settings → About, or the URL after /groups/
$DatasetId   = "<semantic-model-guid>" # Semantic model settings URL after /datasets/
$Partitions  = @("2026Q3", "2026Q410")  # <-- replace with the real names from Tabular Editor

$body = @{
    type           = "full"            # full | dataOnly | calculate | clearValues | automatic
    commitMode     = "transactional"   # transactional (all or nothing) | partialBatch
    maxParallelism = 2
    retryCount     = 2
    objects        = @($Partitions | ForEach-Object { @{ table = "Sales"; partition = $_ } })
} | ConvertTo-Json -Depth 5

$url = "groups/$WorkspaceId/datasets/$DatasetId/refreshes"

if ($DryRun) {
    Write-Host "POST https://api.powerbi.com/v1.0/myorg/$url"
    Write-Host $body
    return
}

# Interactive sign-in. For unattended runs: -ServicePrincipal -Credential $cred -Tenant $tenantId
Connect-PowerBIServiceAccount | Out-Null

# POST returns 202 Accepted; the request id is in the Location header, which
# Invoke-PowerBIRestMethod does not expose, so read the newest refresh entry instead.
Invoke-PowerBIRestMethod -Url $url -Method Post -Body $body
Start-Sleep -Seconds 5
$latest = (Invoke-PowerBIRestMethod -Url "$url`?`$top=1" -Method Get | ConvertFrom-Json).value[0]
$requestId = $latest.requestId

do {
    Start-Sleep -Seconds 15
    $status = Invoke-PowerBIRestMethod -Url "$url/$requestId" -Method Get | ConvertFrom-Json
    Write-Host ("{0}  status={1}" -f (Get-Date -Format "HH:mm:ss"), $status.status)
} while ($status.status -in @("Unknown", "InProgress"))

# Per-partition outcome (enhanced refreshes only)
$status.objects | Format-Table table, partition, status
if ($status.status -ne "Completed") { $status.messages | Format-List }
