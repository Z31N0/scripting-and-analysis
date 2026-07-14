#!/bin/bash

number_guessing_game(){
  secret_number=$((($RANDOM % 100) + 1))
  max_attempts=7
  attempts=0

  echo "Welcome to the Number Guessing Game!"
  echo "I'm thinking of a number between 1 and 100. Can you guess it in $max_attempts tries?"


  while [ $attempts -lt $max_attempts ]; do
      echo # for new line
      read -p "Enter your guess: " guess
      ((attempts++))

      if [ $guess -le $secret_number ]; then
          echo "Too low! Try a higher number."
      elif [ $guess -gt $secret_number ]; then
          echo "Too high! Try a lower number."
      else
          echo "Congratulations! You guessed the number in $attempts attempts!"
          break
      fi

      remaining_attempts=$((max_attempts - $attempts))
      echo "Attempts left: $remaining_attempts"
  done

  echo # for new line
  echo "Game over! The number was $secret_number. Better luck next time!"



}

number_guessing_game