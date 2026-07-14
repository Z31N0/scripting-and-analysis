**Exercise: Building a Keylogger with Object-Oriented Programming**

**Goal:**
You will implement a keylogger in Python using object-oriented principles. The keylogger must record keystrokes and periodically save them to a file or send them via email.

**Required Libraries:**

- `keyboard` (for capturing keystrokes - 3rd party: pip install keyboard)
- `smtplib` (for sending emails via SMTP)
- `threading.Timer` (for executing tasks periodically)
- `datetime` (for tracking timestamps)
- `email.mime.multipart` and `email.mime.text` (for formatting emails)

**Requirements:**

1. Create a class named `Keylogger`.
2. The class must have a constructor that:
   - Accepts an interval (in seconds) for how often logs are written or sent.
   - Accepts a reporting method (`file` or `email`).
3. A method `key_press(self, event)` that collects keystrokes.
4. A method `create_filename(self)` to generate a filename based on timestamps.
5. A method `save_to_file(self)` to save logs to a file.
6. A method `report(self)` that periodically saves or sends collected logs.
7. A method `start(self)` that activates the keylogger.

**Additional Class:**
In addition to the `Keylogger` class, you must implement a separate `MailSender` class responsible for email functionality.

1. The `MailSender` class must have a constructor that:
   - Accepts an email address and password.
2. A method `prepare_mail(self, message)` to format an email message.
3. A method `sendmail(self, message)` that sends the logs via email.

**Step-by-Step Instructions:**

1. Define the `Keylogger` class and the `__init__` constructor.
2. Implement the `key_press(self, event)` method to store keystrokes in a string.
3. Create the `create_filename(self)` method to generate a unique filename.
4. Write the `save_to_file(self)` method to store logs in a text file.
5. Implement the `MailSender` class with `prepare_mail(self, message)` and `sendmail(self, message)`.
6. Implement `report(self)`, which saves or sends logs depending on the reporting method, and then restarts.
7. Implement `start(self)`, where:
   - `keyboard.on_release` is used to detect keystrokes.
   - `report()` starts with a timer.
   - `keyboard.wait()` blocks execution until the user stops the program.

**Challenges:**

- Ensure that special keys like 'Enter' are correctly recorded.
- Add error handling for sending emails.
- Optimize the log format for readability.
- Add an option to stop the keylogger without forcibly terminating the program.

**Bonus:**

- Extend the functionality with log encryption.

**Assignment:**
Write the complete `Keylogger` and `MailSender` classes according to the specifications above and test them by saving the output locally or sending it to a test email address.