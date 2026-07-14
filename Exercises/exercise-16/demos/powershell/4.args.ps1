param (
    [Parameter(Mandatory=$true)] [string]$Name,
    [int]$Count = 1,
    [bool]$Enabled = $false
)

Write-output "$name and $count"

