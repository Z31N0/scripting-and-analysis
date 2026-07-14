# Bash Scripting

* [Basics of Bash](#basics-of-bash)
* [Variables and Conditionals](#variables-and-conditionals)
* [Looping Structures](#looping-structures)
* [Number Guessing Game Logic](#number-guessing-game-logic)
* [Password Generator Breakdown](#password-generator-breakdown)
* [Directory Backup Using tar](#directory-backup-using-tar)
* [File Sorter by Extension](#file-sorter-by-extension)
* [Custom Greeting Script with Arguments](#custom-greeting-script-with-arguments)
* [Sourcing Other Scripts](#sourcing-other-scripts)
* [Best Practices and Tips](#best-practices-and-tips)
* [Common Bash Tools](#common-bash-tools)

---

## Basics of Bash

### Echo Command

```bash
echo "Hello World!"
```

* `echo`: Prints the given string to the terminal.
* Double quotes allow variable substitution.

### Script Arguments

```bash
echo "Script name: $0"
echo "First argument: $1"
echo "Second argument: $2"
```

* `$0`: Name of the script.
* `$1`, `$2`, etc.: Positional parameters (arguments to the script).

### Conditional Argument Check

```bash
if [ "$#" -ne 3 ]; then
  echo "Usage: $0 <name> <age> <count>"
  exit 1
fi
```

* `$#`: Number of arguments passed.
* `-ne`: Not equal comparison.

---

## Variables and Conditionals

### Variable Declaration

```bash
user="arne"
echo "Hello $user!"
```

* No space around `=` in variable assignment.
* `$user`: Refers to the value of the variable.

### If-Else Block

```bash
age=19
if [ "$age" -ge 18 ]; then
  echo "$age is older than 18"
else
  echo "You are a minor"
fi
```

* `-ge`: Greater than or equal to.
* Brackets `[ ]` are required for conditionals.

---

## Looping Structures

### For Loop (Array)

```bash
fruits=("Apple" "Banana" "Cherry")
for fruit in "${fruits[@]}"; do
  echo "$fruit"
done
```

* `${fruits[@]}`: All elements of the array.

### For Loop (C-style)

```bash
for i in {1..3}; do
  echo "Count: $i"
done
```

* `{1..3}`: Brace expansion to generate sequence.

### While Loop

```bash
counter=0
while [ $counter -lt 5 ]; do
  echo "$counter"
  ((counter++))
done
```

* `((counter++))`: Arithmetic increment.

---

## Number Guessing Game Logic

```bash
secret_number=$(( ($RANDOM % 100) + 1 ))
```

* `$RANDOM`: Generates a random number.
* `$(( ))`: Arithmetic evaluation.

```bash
read -p "Enter your guess: " guess
```

* `read -p`: Prompt user for input.

```bash
remaining_attempts=$((max_attempts - attempts))
```

* Subtracts attempts from the max.

---

## Password Generator Breakdown

```bash
chars='A-Za-z0-9!@#$%^&*()_+{}[]:;<>?,./'
password=$(< /dev/urandom tr -dc "$chars" | head -c "$length")
```

* `/dev/urandom`: Random byte generator.
* `tr -dc`: Deletes all but specified characters.
* `head -c`: Output first N characters.

---

## Directory Backup Using tar

```bash
date_str=$(date +%Y-%m-%d)
tar -czf "backup-$date_str.tar.gz" -C "$(dirname "$source_dir")" "$(basename "$source_dir")"
```

* `date +%Y-%m-%d`: Format date.
* `tar -czf`: Create compressed tarball.
* `-C`: Change directory before archiving.

---

## File Sorter by Extension

```bash
extensions=$(ls | grep -Eo '\.[^.]+$' | cut -d. -f2)
```

* `grep -Eo`: Extended regex, only matching part.
* `cut -d. -f2`: Extract file extension.

```bash
find . -type f -name "*.$extension" -exec mv {} $extension \;
```

* `find`: Locate files.
* `-exec mv {} dir \;`: Move each found file to the directory.

---

## Custom Greeting Script with Arguments

```bash
today=$(date +"%Y-%m-%d")
for ((i=1; i<=count; i++)); do
  echo "Hello $name, you are $age and today's date is $today"
done
```

* `for ((i=...))`: C-style loop.
* `date +"%Y-%m-%d"`: Formatted current date.

---

## Sourcing Other Scripts

```bash
source config.sh
echo "DB: $DB_HOST"
```

* `source`: Runs another script in the current shell context.

### `config.sh` Example

```bash
DB_HOST="localhost"
DB_USER="admin"
```

---

## Best Practices and Tips

* Always quote variables: `"$var"`
* Use `#!/bin/bash` at the top of your script.
* Use `set -e` to stop on error in critical scripts.
* Use `chmod +x script.sh` to make scripts executable.

---

## Common Bash Tools

| Tool   | Use Case                         |
| ------ | -------------------------------- |
| `date` | Print and format dates           |
| `tar`  | Archive and compress files       |
| `tr`   | Translate/delete characters      |
| `cut`  | Split lines by delimiter         |
| `head` | Show first N lines or characters |
| `grep` | Search text using regex patterns |
| `find` | Search files and directories     |
