# Exercise 7
You can find the related files for this exercise in the [lecture's repository](https://gitlab.ti.howest.be/ti/2024-2025/s2/scripting-and-code-analysis/input-saca/nl/lesson_07/-/tree/master/exercises) under `exercises/` folder.

# Working with command line arguments
In the lecture we have seen the use of `sys.argv` for passing arguments to a Python script. Modify your script for Exercise 2, Math Interpreter such that it works by getting arguments form command line and place your solution code in `00-command-args.py`.

In other words, to calculate each expression, instead of using the input() we will use the following syntax: `python 00-command-args.py x y z` where as stated in exercise 2:

* x is an integer
* y is +, -, **"*"**, or / (note that * is expressed as **"*"** so you should use `python 00-command-args.py 2 "*" 3` for multiplication)
* z is an integer

For instance, if the user enters command `python 00-command-args.py 2 - 3`, your program should output -1.0. 

Now try to express multiplication without the string quotes (i.e. use * instead of "*"). Can you debug and explain this behavior? Talk to your partner, search online, or use GenAI to understand what is happening.

# Do It Yourself (DIY): Try working with Google APIs as we have seen in the lecture

In the lecture we have seen how we can make API calls with Google Drive. Now, write your own Python code to make those API calls to your *own* Google Drive. [Google API Explorer](https://developers.google.com/apis-explorer) gives you a list of all the APIs that you can browser. Use the demo code provided in the [Lecture's GitLab page](https://gitlab.ti.howest.be/ti/2024-2025/s2/scripting-and-code-analysis/input-saca/nl/lesson_07/-/tree/master/demos) to get started. Place this code in the `01-google-api.py` in your own repository.  We don't want to see all the files in your Google Drive, so modify the JSON response to contain only one file. Store the modified JSON response in `my_google_drive_files.json` You can also find the workflow of obtaining a Google API token in `get_google_api_key.mov`.


> Bonus: There is a lot that you can do via the Drive API, you can create files, add files and remove files. Try to make a new Docs file and call it `saca_exercise_7` (while you can also do this via API calls, it's best to make this file manually) then via the API search for this file and save the JSON response as `google_api_bonus.json` file. You can find documentation on how to search your drive [here](https://developers.google.com/drive/api/guides/search-files)


# AI-assisted programming:
In this part of the exercise you will try to understand certain Python code which is used in Django framework (a web application development framework for Python).

Go to the `exercises/django/` folder. Open `utils.py` in your vscode and check out `popen_wrapper()` function and understand what it does. This is a simple function with one line of code so don't use any AI tool just yet.

To make sure you understand the code in this function, your next task is to copy the `open_wrapper` function (and the required imports) to your own Python script file at `03-popen-wrapper.py`. Write some example cases for `open_wrapper` and make sure that the code runs without any errors.

Now let's try to understand a more complex script from Django codebase that uses `open_wrapper` function. Check out `makemessages.py`, search for invocations of `open_wrapper` inside this script, try to understand what happens at each invocation. You are allowed (and even encouraged!) to use AI tools for this exercise :-). The code in this file has many of the functionalities we have seen in the lecture (working with files, filesystem, etc). However, this task shouldn't take more than 20 mins of your time. Your job is finished when you roughly know:

* What pot files are
* In case you need to work with pot files in future, where do you need to look for tool support (Django? Python? ChatGPT? or GNU?)
