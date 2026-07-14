#!/bin/bash

if [ "$#" -ne 3 ]; then
    echo "Usage: $0 <name> <age> <count>"
    exit 1
fi

# Assign arguments to variables
name="$1"
age="$2"
count="$3"

# Get today's date using the Linux date command


today=$(date +"%Y-%m-%d")

# Print the message for the specified count
for ((i=1; i<=count; i++)); do
    echo "Hello $name, you are $age and today's date is $today"
done