import email
from email import policy

def read_email_file(filename):
    with open(filename, 'rb') as fp:
        msg = email.message_from_binary_file(fp, policy=policy.default)
    return msg


def has_header(msg, header): #Checks if an email message contains a certain header.
    return header.lower() in get_header(msg)

def get_header(msg, header): #Returns the value for a certain header (if exists)
    for k, v in msg.items():
        if (k.lower() == header.lower()):
            return v

def get_headers(msg):#Returns the name of all the headers in an email
    headers = [header.lower() for header in msg.keys()]
    return headers


def get_body(msg):
    return msg.get_content() 

def has_html(msg):
    """indicating if the email is has an HTML subpart"""
    return msg.get_body(preferencelist=('html')) is not None

def get_html(msg):
    if(not has_html(msg)):
        raise EmailHTMLExtractionException()
    else:
        return msg.get_body(preferencelist=('html')).get_content()

class EmailHTMLExtractionException(Exception):
    # Raised when trying to extact HTML from an email without HTML part
    def __init__(self):
        Exception.__init__(self)