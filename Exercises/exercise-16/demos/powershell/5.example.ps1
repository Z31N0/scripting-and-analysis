param (
    [Parameter(Mandatory=$true)]
    [string]$Name,
    [int]$NumberCount = 1,
    [string]$Age = "18+"
)

$today = Get-Date -Format "dddd, MMMM dd, yyyy"

for ($i = 1; $i -le $NumberCount; $i++) {
    Write-Output "Hello $Name, you are $Age and today is $today"
}