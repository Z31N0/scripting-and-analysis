# Bash and PowerShell Scripting

## Why?

Despite Python's versatility, Bash and PowerShell remain essential because they provide native, low-overhead access to 
system operations, superior pipeline processing (text in Bash, objects in PowerShell), and deep integration with their
respective OS environments—making them faster and more efficient for many system administration tasks, command-line 
tool chaining, and interactive exploration. 

They're always available in their native environments, require no additional dependencies, and excel at tasks where
Python would be overkill, such as quick file operations, process management, or combining existing utilities.


## Bash Scripting

### Shebang
Before writing a Bash script, always start with a shebang (#!). While not strictly required on all systems, it ensures
the correct interpreter is used.

The shebang tells the OS which interpreter should execute the script. A common example is using:
```#!/bin/bash  ```

This specifies the standard Bash shell. However, the shebang is only necessary when directly executing a script:
```
./script.sh       # Shebang matters (uses `/bin/bash`)  
bash script.sh    # Shebang ignored (explicitly uses Bash) 
```


### Basic structures

#### Variables
In Bash, we define a variable in the following way:

```
user="Arne"  
```

Note that the variables are defined without spaces around the ``=`` sign, adding spaces will cause an error. 

Once declared we can use/reference the variable using ``$`` 

``
echo "Hello, $user!"  
``


#### Conditionals
The syntax an if-else structure in bash is quite unique compared to other languages for example:
```
if [ "$age" -ge 18 ]; then  
    echo "You are an adult."  
else  
    echo "You are a minor."  
fi  
```

Key differences from other languages:

1.Conditions are enclosed in ``[ ]`` or ``[[ ]]``.

2.The block ends with fi (reverse of if).

3.Comparison operators differ:

- -eq (equal)

- -lt (less than)

- -le (less than or equal)

- -gt (greater than)

- -ge (greater than or equal)

- -ne (not equal)

#### Loops

to do a basic for loop where you iterate over numbers you can use this for loop structure:

```
for i in {1..3}; do  
  echo "Count: $i"  
done  
```

Iterating over a list is done in a similar way:

```
fruits=("Apple" "Banana" "Cherry")
for fruit in "${fruits[@]}"; do
  echo "$fruit"
done
```

The fruits[@] notation takes some getting used to but this will expand into all the proper elements, else we would 
just get the first element.


Note that we have to enclose the structure in a ``do done`` block

A while loop on the other hand uses a combination of concepts seen in the if and for structures:
```
count=1  
while [ $count -le 3 ]; do  
  echo "Count: $count"  
  ((count++))  
done  
```

again we use ``[]`` and envelop the code inside a ``do done`` block. The new thing here is the usage of ``(())`` to 
increment the count value.


### Command line arguments
Command line arguments are passed as positional parameters. Each script has a few parameters by default.

If we call our script like this:


```./script.sh foo bar ```

then inside the script we gain access to the following variables
```
#!/bin/bash  
echo "Script name: $0"  
echo "First argument: $1"  
echo "Second argument: $2"  
```

``$0`` will always be the name of the script. While ``$1`` is the first argument, ``$2`` the second and so on.


#### Example

Let's combine all concepts into an example. Let's create a script that takes a name, age and a count. It will then print
the output ``Hello name, you are age and today's date is today`` with today being the date obtained by using the
appropriate bash command

```
#!/bin/bash

# Check if all required arguments are provided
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
```


### Integrating Linux commands

In our script we can execute other commands and use their data for further operations:

```
curr_date=$(date)  
echo "Today is $curr_date"  

file_count=$(ls | wc -l)  
echo "Files: $file_count"  
```

In other words ``$()`` will capture output send to the stdout and can be used later


### Running a script on Login
When we have a login you add the script to the  ``~/.profile`` file, or if you want to do it per terminal session
add it to ``~/.bashrc``.

### Sourcing other scripts

Using source inside of script we can get the variables. If we have a script containing the following variables:

```
DB_HOST="localhost"  
DB_USER="admin"  
```

we can access these variables inside another script like this:

```
#!/bin/bash  
source config.sh  # Imports DB_HOST, DB_USER  
echo "DB: $DB_HOST"  
```

## Powershell scripting

### Basics
#### Cmdlet Structure
PowerShell commands (cmdlets) follow a consistent ```Verb-Noun``` pattern like for example
```Get-Process  # Get is the verb and Process is the Noun```

### Discovery workflow

The base of this workflow are 2 cmdlets, the ``Get-Command <value>`` and ``Get-help <cmdlet>``.

Using ``Get-Command`` will help you find the command you need. For example if you want to see all commands pertaining
to services, you can use the following

```

Get-Command *service*
```
Note the * wildcard on each side

When we then want to see the command in detail we can use ```Get-Help``` eg: for the cmdlet ``Get-Service``

```
Get-Help Get-Service                # Basic syntax  
Get-Help Get-Service -Examples      # Practical examples  
Get-Help Get-Service -Full          # Detailed technical reference  
```


### Syntax

#### Variables

In a similar way as bash, we define variables using ``$`` note that spaces do not matter:
```
$name = "John Doe"  
$age = 30  
$services = Get-Service  # Capture command output  
```

We can then use the variables like this: 

```
Write-Output "Hello, $name! Age: $age" 
```

#### Conditionals
```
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
```

Similar to bash we use comparators like ```-eq, -gt,...```


#### Loops

For loop with counter:
```
for ($i = 1; $i -le 5; $i++) {  
    Write-Output "Iteration $i"  
}  
```

For loop with items:
```
$fruits = "Apple", "Banana", "Cherry"  
foreach ($fruit in $fruits) {  
    Write-Output "Fruit: $fruit"  
}  
```

While loop: 
```
$counter = 1  
while ($counter -le 3) {  
    Write-Output "Counter: $counter"  
    $counter++  
}  
```


## Command line arguments

Command line arguments can also be passed the script. This must be done as the first non-comment line of your script

```
param (  
    [Parameter(Mandatory=$true)] [string]$Name,  # Required  
    [int]$Count = 1,                             # Optional (default: 1)  
    [bool]$Enabled = $false                      # Boolean flag  
)  
```

We can enforce the usage of a parameter using the ```Mandatory=$true``` parameter and also add some default values
eg: ```$Count = 1```

## Example:

Let's make a script using all the concepts learned similar to the bash script. We will write a script that takes a
name (required), a count, and an age(optional)

We then print the message "Hello $name, you are $age years old and today is $date" for as many times as the number
passed

The age will be 18+ if non is provided, and the date will be gained using the build-in cmdlet

```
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
```