function number_guessing_game() {
    $secret_number = Get-Random -Minimum 1 -Maximum 101
    $max_attempts = 7
    $attempts = 0

    Write-Output "Welcome to the Number Guessing Game!"
    Write-Output "I'm thinking of a number between 1 and 100. Can you guess it in $max_attempts tries?"

    while ($attempts -lt $max_attempts) {
        $guess = Read-Host "`nEnter your guess: "
        $attempts++
        
        if ($guess -lt $secret_number) {
            "Too low! Try a higher number."
        } elseif ($guess -gt $secret_number){
            "Too high! Try a lower number."
        } else {
            "Congratulations! You guessed the number in $attempts attempts!"
            return
        }

        $remaining_attempts = $max_attempts - $attempts
        Write-Output "Attempts left: $remaining_attempts"
    }
    Write-Output "`nGame over! The number was $secret_number. Better luck next time!"
}
number_guessing_game