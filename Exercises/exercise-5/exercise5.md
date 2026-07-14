# Exercise 5:

In this exercise session we will be working with an email dataset file to get your hands on working with filesystem and parsing HTML files.

1. The dataset we will be working with is a dataset of Belgian newsletter emails (i.e. newsletter emails are those that you receive when you subscribe or use certain online services). Go to [Zendo](https://zenodo.org/records/10245873) and download the dataset [`protonmail_BE_newsletters.tgz`](https://zenodo.org/records/10245873/files/protonmail_BE_newsletters.tgz?download=1).
1. Create a virtual environment for your project. 
1. Activate your venv and install the requirements.txt by running `pip install -r requirements.txt`.

# Dataset structure
If you unzip the downloaded dataset you see the following folder structure:

    protonmail_BE_newsletters
        |_ mila.aerts_protonmail.com/
        |   |_ Inbox/
        |_ noah.maes_protonmail.com/
            |_ Inbox/

The Inbox folder is a dump of inboxes of two email addresses mila.aerts@protonmail.com and noah.maes@protonmail.com. Each inbox contains a set of email files stored as `.eml` files.

> **Disclosure:** In the exercise session 3 we have learnt how to work with email files. This exercise session build upon the code you developed in exercise session 3. If you didn't finish exercise 3, you might want to take some time to either finish that session first, or analyze [the solution](https://gitlab.ti.howest.be/ti/2024-2025/s2/scripting-and-code-analysis/input-saca/nl/lesson_03/-/tree/main/solutions) to integrate the desired functionality in your code. 

# Working with filesystem

In the making of this exercise, we have realized that there are three redundant files in one of the inboxes. Namely, there are three files that are not email files `.eml` files in one of the inboxes.
Your first task is to find those three files and remove them. Write the script that does this job in `00-delete-files.py`.


Write your code in `01-list-files.py` to create a list of the absolute path to all the email files in this dataset and store this in emails.txt. For example on my machine (MacOS) the unzipped file is located in my Download folder so one of the line in emails.txt is:
    `/Users/shirin/Downloads/protonmail_BE_newsletters/noah.maes_protonmail.com/Inbox/eK2C2SUgbL_QJ5Hm6cSeQwtKC1xoYREz7ISmHluYcC9wIPxTy5ZYjh-KB0XCes36BPLaahp9qA4IjIWGkhIlOg__.eml`

# Rename all the files
Write a code in `02-rename.py` that changes the filename for every `.eml` file in these two inboxes (you can use `shutil.move` for that purpose). The new filename needs to be the POSIX timestamp at which the email was received. Use the helper module `parse_emails.py` and solution of exercise 3 for this task. 

> Disclosure: If you haven't removed the 3 problematic files in this dataset, your rename process will fail. Alternatively, use can use exceptions to handle these cases. Or maybe you can now delete these files from your machine to make sure they won't cause any error message again.

# Read the HTML part of the email
With the filenames changed, run the `01-list-files.py` again to get an updated list of email files. Now implement `03-html-email.py` such that it reads each email file (listed in new `email.txt`) and use the `get_html()` from the `parse_emails.py` helper to get the HTML part of the email. 

> **Intermezzo:** In the `parse_emails.py` file there is also an `EmailHTMLExtractionException` class defined. Can you understand when this exceptions is raised by analyzing the code? 
>> (Some time later) The answer is because we want our code to correctly handle the case where the email has no HTML part (e.g. the example email in the exercise session 3 `test.eml` had no HTML part). All the email files in this dataset do contain an HTML part (given that you have remove the three problematic files of the previous exercise from your machine ;-))

While `get_html()` give you the HTML part on an email, as discussed in the lecture there is not much that we can do with its return value as is.
Do you know why? (try printing the type of the returned object).

To turn the retuned value into a usable object use Beautiful Soup to parse it (i.e. to parse the HTML part). 
Select a few email files and work with their HTML object. For example save the HTML part as a separate file and open it in your browser, get the list of all the links in these email and use `requests` to make some requests. Check the status of responses, does most of your request succeed or fail? :-) 

> Answer: It is likely that the requests fail because these email files are old, and their links an images are outdated.

There is no TODO for working with `requests` the whole point of this part of the exercise is to get your hands on scraping an HTML file and making some HTTP requests :-)