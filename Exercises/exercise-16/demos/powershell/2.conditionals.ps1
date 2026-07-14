$temperature = 25

if ($temperature -gt 30) {
    Write-Output "It's hot outside!"
}
elseif ($temperature -gt 20) {
    Write-Output "Nice weather!"
}
else {
    Write-Output "It's chilly!"
}


