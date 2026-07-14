for ($i = 1; $i -le 5; $i++) {
    Write-Output "Iteration $i"
}


$fruits = "Apple", "Banana", "Cherry"
foreach ($fruit in $fruits) {
    Write-Output "Fruit: $fruit"
}

$counter = 1
while ($counter -le 3) {
    Write-Output "Counter: $counter"
    $counter++
}

