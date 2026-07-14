from parse_emails import *
from datetime import datetime
"""
TODO:
1. Using the functions provided in parse_email.py read your email (or test.eml),
check the headers of the email to see the value of the 'date' header.

2. Try to convert the value of the 'date' header to a datetime object 
Hint: datetime.strptime is the function you need.

3. Implement the get_body(msg) function in parse_emails.py. 

4. Save the body of the email in a email_message.txt file
"""
# 1. Using the functions provided in parse_email.py read your email (or test.eml), check the headers of the email to see the value of the 'date' header.
email = read_email_file("test.eml")
date = get_header(email, 'date')

# 2. Try to convert the value of the 'date' header to a datetime object Hint: datetime.strptime is the function you need.
datetime_object = datetime.strptime(date, '%a, %d %b %Y %H:%M:%S %z')

# 3. Implement the get_body(msg) function in parse_emails.py.
body = get_body(email)

# 4. Save the body of the email in a email_message.txt file
with open("email_message.txt", "w") as email_msg:
    print(body, file=email_msg)
