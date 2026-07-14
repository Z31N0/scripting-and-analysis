# Exercise 3: 

This session is focused on helping you get familiar with:

* working with files in Python
* structuring your code as internal project modules.
* built-in modules and modules in Python Standard Library.

### Working with files in Python

To get your hands on working with files, this exercise uses the Python [turtle module](https://docs.python.org/3/library/turtle.html). 
Go to `0-files` directory and use your terminal to execute `main.py` (e.g. python3 main.py). As you see executing this file results in a with a turtle moving around :-) 

Now open `main.py` in your IDE (i.e. VS Code). Read the code, and use the documentation to understand what is happening. Choose different values for arguments of `forward` and `right` function to change the trajectory of your turtle :-)

Your job in this exercise is to implement the `draw_attractive_design` The `turtle.txt` file contain instructions for moving the turtle.  Each line is either a command to move the turtle. Or changes the color of the drawing pen. All you need to do is the following:
1. Read the file line by line
1. For each line call the appropriate function:
    * `color,_` should result in calling the function `pen.color(_)` with the specified color (e.g.`color, _` result in `calling pen.color("red")`)
    * If this is a command (i.e. a string starting with `right` or `forward`) to move the turtle call the corresponding function with the right argument (e.g. `forward,200` should result to the following call `pen.forward(200)` and `right,61` should call `pen.right(61)`)
1. Have fun!
1. Once you have the solution implemented, restructure (i.e. *refactor*) your code so that 

### Working with datetime objects
One of the frequently used module in the Python standard library is the [datetime module](https://docs.python.org/3/library/datetime.html#module-datetime). Your task is to find the datetime methods that enable you to implement the todos in `1-dates/main.py` :-)

> **Important:** For this excercise we will be **ONLY** using the datetime objects. So when searching for modules to compelete this excercise, only use the methods listed under [datetime objects](https://docs.python.org/3/library/datetime.html#datetime-objects).


### Reading and Parsing Emails
In this exercise (and next week) we will be working with email files (i.e. EML files). Just like HTML files which are rendered in a browser, EML files are the machine readable version of your email messages. Your email client (e.g. Gmail, Outlook) will rendered this file for you to a human readable representation. Open your browser and go to your Howest mailbox. For each message there is an option to download the message, giving you access to the EML file. 

![How to download an EML file](images/email_dnl.png "Outlook")


> Disclosure: It could be that email download option is unavailable for students, if so, use the `test.eml` file provided in the exercise directory.

Go to exercises/2-emails and implement the TODOs :-)

