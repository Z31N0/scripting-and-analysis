# Object-Oriented Programming
## Intro
There are different paradigms of programming. As you learn other languages, you will start recognizing patterns like these.
Up until this point, you have worked procedurally step-by-step.
Object-oriented programming (OOP) is a compelling solution to programming-related problems.
To begin, type code `student.py` in the terminal window and code as follows:
```python
name = input("Name: ")
house = input("House: ")
print(f"{name} from {house}.")
```
> Notice that this program follows a procedural, step-by-step paradigm: Much like you have seen in prior parts of this course.

Like we've seen in previous sessions, we can create methods to abstract away parts of this program:
```python
def main():
    name = get_name()
    house = get_house()
    print(f"{name} from {house}")

def get_name():
    return input("Name: ")

def get_house():
    return input("House: ")

if __name__ == "__main__":
    main()
```
> Notice how `get_name` and `get_house` abstract away some of the needs of our `main` method. Further, notice how the final lines of the code above tell the compiler to run the `main` method.

We can further simplify our program by storing the student as a tuple. A tuple is a sequences of values. Unlike a list, a tuple can’t be modified. In spirit, we are returning two values.
```python
def main():
    name, house = get_student()
    print(f"{name} from {house}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return name, house

if __name__ == "__main__":
    main()
```
Packing that `tuple`, such that we are able to return both items to a variable called student, we can modify our code as follows.
```python
def main():
    student = get_student()
    print(f"{student[0]} from {student[1]}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return (name, house)

if __name__ == "__main__":
    main()
```
If we want to provide our fellow programmers flexibility, we could utilize a `list` as follows, instead of the previously used tuples.
```python
def main():
    student = get_student()
    if student[0] == "Padma":
        student[1] = "Ravenclaw"
    print(f"{student[0]} from {student[1]}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return [name, house]

if __name__ == "__main__":
    main()
```
> Notice the big difference between the use of both. Tuples are immutable, meaning we cannot change those values. Immutability is a way by which we can prgram defensively and secure.

The final possible solution is using a dictionary. Recall that dictionaries provide a key-value pair.
```python
def main():
    student = get_student()
    if student["name"] == "Padma":
        student["house"] = "Ravenclaw"
    print(f"{student['name']} from {student['house']}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return {"name": name, "house": house}

if __name__ == "__main__":
    main()
```

## Classes
Classes are a way by which, in object-oriented programming, we can create our own type of data and give them names.
A class is like a mold for a type of data – where we can invent our own data type and give them a name.
Any time you create a class and you utilize that blueprint to create something, you create what is called an “object” or an “instance”. In the case of our code, student is an object.
```python
class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    student = Student(name, house)
    return student

if __name__ == "__main__":
    main()
```
> Notice that within `Student`, we standardize the attributes of this class. We can create a method within class Student, called a “method”, that determines the behavior of an object of class Student. Within this method, it takes the `name` and `house` passed to it and assigns these variables to this object. Further, notice how the constructor student = Student(name, house) calls this method within the Student class and creates a student. `self` refers to the current object that was just created.

We can simplify our `get_student`-method, by immediately returning a Student object:
```python
def get_student():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)
```

## raise
Object-oriented program encourages you to encapsulate all the functionality of a class within the class definition. What if something goes wrong? What if someone tries to type in something random? What if someone tries to create a student without a name? Modify your code as follows:
```python
class Student:
    def __init__(self, name, house):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)

if __name__ == "__main__":
    main()
```
> Notice how we check now that a name is provided and a proper house is designated. It turns out we can create our own exceptions that alerts the programmer to a potential error created by the user called `raise`. In the case above, we raise `ValueError` with a specific error message.
It just so happens that Python allows you to create a specific method by which you can print the attributes of an object (coincidince?!). Although Python is a soft-type syntax, we now `str` helps us to write text. Modify your code as follows:
```python
class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house}"

def main():
    student = get_student()
    print(student)

def get_student():
    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ")
    return Student(name, house, patronus)

if __name__ == "__main__":
    main()
```
> Notice how `def __str__(self)` provides a means by which a student is returned when called. Therefore, you can now, as the programmer, print an object, its attributes, or almost anything you desire related to that object.
`__str__` is a built-in method that comes with Python classes. It just so happens that we can create our own methods for a class as well! Modify your code as follows:
```python
class Student:
    def __init__(self, name, house, patronus=None):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        if patronus and patronus not in ["Stag", "Otter", "Jack Russell terrier"]:
            raise ValueError("Invalid patronus")
        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house}"

    def charm(self):
        match self.patronus:
            case "Stag":
                return "🐴"
            case "Otter":
                return "🦦"
            case "Jack Russell terrier":
                return "🐶"
            case _:
                return "🪄"

def main():
    student = get_student()
    print("Expecto Patronum!")
    print(student.charm())

def get_student():
    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ") or None
    return Student(name, house, patronus)

if __name__ == "__main__":
    main()
```
> Notice how we define our own method `charm`. Unlike dictionaries, classes can have built-in methods called methods. In this case, we define our charm method where specific cases have specific results. Further, notice that Python has the ability to utilize emojis directly in our code.

## Class Methods
Sometimes, we want to add functionality to a class itself, not to instances of that class.
`@classmethod` is a function that we can use to add functionality to a class as a whole.
Here’s an example of not using a class method. In your terminal window, type `code hat.py` and code as follows:
```python
import random

class Hat:
    def __init__(self):
        self.houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]

    def sort(self, name):
        print(name, "is in", random.choice(self.houses))

hat = Hat()
hat.sort("Harry")
```
> Notice how when we pass the name of the student to the sorting hat, it will tell us what house is assigned to the student. Notice that `hat = Hat()` instantiates a hat. The `sort` functionality is always handled by the instance of the class `Hat`. By executing `hat.sort("Harry")`, we pass the name of the student to the `sort` method of the particular instance of Hat, which we’ve called hat.
We may want, though, to run the `sort` function without creating a particular instance of the sorting hat (there’s only one, after all!). We can modify our code as follows:
```python
import random

class Hat:
    houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]

    @classmethod
    def sort(cls, name):
        print(name, "is in", random.choice(cls.houses))

Hat.sort("Harry")
```
> Notice how the `__init__` method is removed because we don’t need to instantiate a hat anywhere in our code. `self`, therefore, is no longer relevant and is removed. We specify this `sort` as a `@classmethod`, replacing `self` with `cls`. Finally, notice how `Hat` is capitalized by convention near the end of this code, because this is the name of our class.
Returning back to `students.py` we can modify our code as follows, addressing some missed opportunities related to `@classmethods`:
```python
class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"

    @classmethod
    def get(cls):
        name = input("Name: ")
        house = input("House: ")
        return cls(name, house)


def main():
    student = Student.get()
    print(student)

if __name__ == "__main__":
    main()
```
> Notice that get_student is removed and a @classmethod called get is created. This method can now be called without having to create a student first.

## ADD ON
### Global Variables
In other programming languages, there is the notion of global variables that are accessible to any function.
We can leverage this ability within Python. In the text editor window, code as follows:
```python
balance = 0

def main():
    print("Balance:", balance)

if __name__ == "__main__":
    main()
```
> Notice how we create a global variable called `balance`, outside of any function
Since no errors are presented by executing the code above, you’d think all is well. However, it is not! In the text editor window, code as follows:
```python
balance = 0

def main():
    print("Balance:", balance)
    deposit(100)
    withdraw(50)
    print("Balance:", balance)

def deposit(n):
    balance += n

def withdraw(n):
    balance -= n

if __name__ == "__main__":
    main()
```
> Notice how we now add the functionality to add and withdraw funds to and from `balance`. However, executing this code, we are presented with an error! We see an error called `UnboundLocalError`. You might be able to guess that, at least in the way we’ve currently coded `balance` and our `deposit` and `withdraw` functions, we can’t reassign it a value value inside a function.
To interact with a global variable inside a function, the solution is to use the `global` keyword. In the text editor window, code as follows:
```python
balance = 0

def main():
    print("Balance:", balance)
    deposit(100)
    withdraw(50)
    print("Balance:", balance)

def deposit(n):
    global balance
    balance += n

def withdraw(n):
    global balance
    balance -= n

if __name__ == "__main__":
    main()
```
> Notice how the `global` keyword tells each function that `balance` does not refer to a local variable: instead, it refers to the global variable we originally placed at the top of our code. Now, our code functions!
Utilizing our powers from our experience with object-oriented programming, we can modify our code to use a class instead of a global variable. In the text editor window, code as follows:
```python
class Account:
    def __init__(self):
        self._balance = 0

    def deposit(self, n):
        self._balance += n

    def withdraw(self, n):
        self._balance -= n
    
    def __str__(self):
        return f"Balance is {self._balance}"

def main():
    account = Account()
    print(account)
    account.deposit(100)
    account.withdraw(50)
    print(account)

if __name__ == "__main__":
    main()
```
> Notice how we use `account = Account()` to create an account. Classes allow us to solve this issue of needing a global variable more cleanly because these instance variables are accessible to all the methods of this class utilizing `self`.
### Constants
Some languages allow you to create variables that are unchangeable, called “constants”. Constants allow one to program defensively and reduce the opportunities for important values to be altered.
In the text editor window, code as follows:
```python
MEOWS = 3

for _ in range(MEOWS):
    print("meow")
```
> Notice `MEOWS` is our constant in this case. Constants are typically denoted by capital variable names and are placed at the top of our code. Though this looks like a constant, in reality, Python actually has no mechanism to prevent us from changing that value within our code! Instead, you’re on the honor system: if a variable name is written in all caps, just don’t change it!
One can create a class “constant”, now in quotes because we know Python doesn’t quite support “constants”. In the text editor window, code as follows:
```python
class Cat:
    MEOWS = 3

    def meow(self):
        for _ in range(Cat.MEOWS):
            print("meow")

cat = Cat()
cat.meow()
```
Because `MEOWS` is defined outside of any particular class method, all of them have access to that value via `Cat.MEOWS`.