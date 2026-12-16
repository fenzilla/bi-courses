# Lab 11 stretch: list the workspaces you can see, using the MicrosoftPowerBIMgmt module.
# Run in PowerShell 5.1 or 7 on Windows. First time only:
#   Install-Module -Name MicrosoftPowerBIMgmt -Scope CurrentUser
# Then:
#   .\list_workspaces.ps1

Import-Module MicrosoftPowerBIMgmt

# Opens a browser sign-in for your organisational account
Connect-PowerBIServiceAccount | Out-Null

# Workspaces you are a member of (add -Scope Organization if you are a Fabric admin)
Get-PowerBIWorkspace |
    Where-Object { $_.Name -like 'Meridian Analytics*' } |
    Select-Object Name, Id, Type, IsOnDedicatedCapacity, CapacityId |
    Sort-Object Name |
    Format-Table -AutoSize

# Bonus: semantic models in the Prod workspace and their last refresh outcome
$prod = Get-PowerBIWorkspace -Name 'Meridian Analytics (Prod)'
if ($prod) {
    Get-PowerBIDataset -WorkspaceId $prod.Id | ForEach-Object {
        $hist = Invoke-PowerBIRestMethod -Url "groups/$($prod.Id)/datasets/$($_.Id)/refreshes?`$top=1" -Method Get |
                ConvertFrom-Json
        [pscustomobject]@{
            Model       = $_.Name
            LastRefresh = $hist.value[0].endTime
            Status      = $hist.value[0].status
        }
    } | Format-Table -AutoSize
}

Disconnect-PowerBIServiceAccount
