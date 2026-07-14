from send2trash import send2trash

open("the_file_to_get_deleted.txt", 'w')

send2trash('the_file_to_get_deleted.txt') # the file will go to your bin filepython -m pip install requests