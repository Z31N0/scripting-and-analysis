import os
from subprocess import run
from django.utils.encoding import DEFAULT_LOCALE_ENCODING

class CommandError(Exception):
    """
    Custom exception class to handle command execution errors.
    """
    def __init__(self, message, *args):
        # Call the base class constructor with the message and any other arguments
        super().__init__(message, *args)
        self.message = message  # Store the message


def popen_wrapper(args, stdout_encoding="utf-8"):
    """
    Friendly wrapper around Popen.

    Return stdout output, stderr output, and OS status code.
    """
    try:
        p = run(args, capture_output=True, close_fds=os.name != "nt")
    except OSError as err:
        raise CommandError("Error executing %s" % args[0]) from err
    return (
        p.stdout.decode(stdout_encoding),
        p.stderr.decode(DEFAULT_LOCALE_ENCODING, errors="replace"),
        p.returncode,
    )

print(popen_wrapper(["ls","-l"]))