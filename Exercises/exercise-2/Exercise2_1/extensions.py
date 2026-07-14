def main():
    filename = str(input("enter a name: "))
    print(extensions(filename))

def extensions(filename):
    extensions = {
    ".gif":"image/gif",
    ".jpg":"image/jpeg",
    ".jpeg":"image/jpeg",
    ".png":"image/png",
    ".pdf":"application/pdf",
    ".txt":"text/plain",
    ".zip":"application/zip"
    }

    result = "application/octet-stream"

    for extension in extensions:
        if extension in filename:
            result = extensions[extension]

    return result

if __name__ == "__main__":
    main()



