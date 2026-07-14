import os
path_list = ["/Howest/SACA/repo/exercise-5/protonmail_BE_newsletters/mila.aerts_protonmail.com/Inbox/", "/Howest/SACA/repo/exercise-5/protonmail_BE_newsletters/noah.maes_protonmail.com/Inbox/"]

def list_files(paths):
    emails_list = []
    for path in paths:
        one_list = os.listdir(path)
        for filename in one_list:
            full_path = os.path.join(path, filename)
            emails_list.append(full_path)

    with open("emails.txt", "w") as output:
        for item in emails_list:
            output.write(item + "\n")


if __name__ == "__main__":
    list_files(path_list)
