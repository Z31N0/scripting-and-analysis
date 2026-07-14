import os
import parse_emails
from datetime import datetime

with open("emails.txt", 'r') as fp:
    lines = fp.readlines()

    for line in lines:
        file_path = line.strip()  # Remove newlines and spaces
        email = parse_emails.read_email_file(file_path)
        date_str = parse_emails.get_header(email, 'date')

        if date_str is None:
            print(f"Skipping {file_path}: No date found")
            continue  # Skip this email

        try:
            dt = datetime.strptime(date_str, "%a, %d %b %Y %H:%M:%S %z")
            posix_timestamp = int(dt.timestamp())  # Convert to integer

            # Get the directory and rename the file inside the same folder
            dir_name = os.path.dirname(file_path)
            new_file_name = f"{posix_timestamp}.eml"
            new_file_path = os.path.join(dir_name, new_file_name)

            os.rename(file_path, new_file_path)
            print(f"Renamed: {file_path} → {new_file_path}")

        except ValueError as e:
            print(f"Error parsing date '{date_str}' in {file_path}: {e}")
        except FileNotFoundError:
            print(f"Error: File not found - {file_path}")
        except Exception as e:
            print(f"Unexpected error with {file_path}: {e}")
