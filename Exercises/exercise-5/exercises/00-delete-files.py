import os
path1 = "../protonmail_BE_newsletters/mila.aerts_protonmail.com/Inbox/"
path2 = "../protonmail_BE_newsletters/noah.maes_protonmail.com/Inbox/"

def delete_none_eml(path):
    for file in os.listdir(path):
        if not file.endswith(".eml"):
            file_path = os.path.join(path, file)
            os.remove(file_path)

if __name__ == "__main__":
    delete_none_eml(path1)
    delete_none_eml(path2)