#!/bin/bash

# Set default password length to 12
length=12

# Check if user provided a numeric argument for password length
if [[ $1 =~ ^[0-9]+$ ]]; then
  length=$1
fi

# Define the character set: uppercase, lowercase, digits, symbols
chars='A-Za-z0-9!@#$%^&*()_+{}[]:;<>?,./'

# Generate the password:
# - /dev/urandom: generates random bytes
# - tr -dc: deletes all characters except those in $chars
# - head -c $length: limits output to the desired length
password=$(< /dev/urandom tr -dc "$chars" | head -c "$length")

# Output the generated password
echo "Generated password: $password"