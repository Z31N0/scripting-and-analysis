import email
from email import policy

def read_email_file(filename):
    with open(filename, 'rb') as fp:
        msg = email.message_from_binary_file(fp, policy=policy.default)
    return msg

def get_header(msg, header): #Returns the value of a certain header (if exists)
    for k, v in msg.items():
        if (k.lower() == header.lower()):
            return v

def get_headers(msg): #Returns the name of all the headers in an email
    headers = [header.lower() for header in msg.keys()]
    return headers


def get_body(msg):
    body = ""
    for part in msg.walk():
        content_type = part.get_content_type()
        content_disposition = str(part.get("Content-Disposition"))
        if content_type == "text/plain" and "attachment" not in content_disposition:
            body += part.get_payload(decode=True).decode(part.get_content_charset(), errors="ignore") + "\n"
    return body.strip()
