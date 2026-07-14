# PowerShell

1. [Basic Output](#basic-output)
2. [Variables](#variables)
3. [String Interpolation](#string-interpolation)
4. [Getting System Information](#getting-system-information)
5. [Conditional Statements](#conditional-statements)
6. [Loops](#loops)
   * [For Loop](#for-loop)
   * [Foreach Loop](#foreach-loop)
   * [While Loop](#while-loop)
7. [Functions](#functions)
8. [Parameters in Scripts](#parameters-in-scripts)
9. [Date Handling](#date-handling)
10. [Key Concepts](#key-concepts)

---

## Basic Output

```powershell
Write-Output "Hello world!"
```

* `Write-Output`: Sends output to the pipeline. It’s how you print messages in PowerShell.

---

## Variables

```powershell
$name = "John Doe"
$age = 30
```

* Variables in PowerShell start with `$`.
* Strings, numbers, arrays, and objects can all be assigned this way.

---

## String Interpolation

```powershell
Write-Output "$name is $age"
```

* You can inject variables directly into double-quoted strings.

---

## Getting System Information

```powershell
$services = Get-Service
Write-Output "$services"
```

* `Get-Service`: Lists all the services on your system.

---

## Conditional Statements

```powershell
if ($temperature -gt 30) {
    Write-Output "It's hot outside!"
} elseif ($temperature -gt 20) {
    Write-Output "Nice weather!"
} else {
    Write-Output "It's chilly!"
}
```

* `if` / `elseif` / `else`: Used for conditional branching.
* Comparison operators:

  * `-eq`: equal
  * `-ne`: not equal
  * `-gt`: greater than
  * `-lt`: less than
  * `-ge`: greater than or equal
  * `-le`: less than or equal

---

## Loops

### For Loop

```powershell
for ($i = 1; $i -le 5; $i++) {
    Write-Output "Iteration $i"
}
```

* Runs a loop a fixed number of times.

### Foreach Loop

```powershell
$fruits = "Apple", "Banana", "Cherry"
foreach ($fruit in $fruits) {
    Write-Output "Fruit: $fruit"
}
```

* Loops through each item in a collection or array.

### While Loop

```powershell
$counter = 1
while ($counter -le 3) {
    Write-Output "Counter: $counter"
    $counter++
}
```

* Repeats as long as the condition is true.

---

## Functions

```powershell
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
```

* `function`: Used to define a reusable block of code.
* `Get-Random`: Generates a random number.
* `Read-Host`: Reads input from the user.

---

## Parameters in Scripts

### Example 1

```powershell
param (
    [Parameter(Mandatory=$true)] [string]$Name,
    [int]$Count = 1,
    [bool]$Enabled = $false
)
```

* `param` block allows input arguments to be passed into the script.
* `[Parameter(Mandatory=$true)]`: Makes the parameter required.
* Data types include: `[string]`, `[int]`, `[bool]`.
* Default values can be set with `=`.

### Example 2

```powershell
param (
    [string]$Name,
    [int]$NumberCount = 1,
    [string]$Age = "18+"
)
```

* Example with optional parameters and default values.

---

## Date Handling

```powershell
$today = Get-Date -Format "dddd, MMMM dd, yyyy"
```

* `Get-Date`: Returns the current date and time.
* `-Format`: Allows custom formatting (e.g., Monday, January 01, 2024).

---

## Key Concepts

| Concept        | PowerShell Feature            |
| -------------- | ----------------------------- |
| Output text    | `Write-Output`, interpolation |
| Get input      | `Read-Host`                   |
| Random numbers | `Get-Random`                  |
| Functions      | `function name { ... }`       |
| Conditionals   | `if`, `elseif`, `else`        |
| Loops          | `for`, `foreach`, `while`     |
| Parameters     | `param()` block               |
| System info    | `Get-Service`, `Get-Date`     |
