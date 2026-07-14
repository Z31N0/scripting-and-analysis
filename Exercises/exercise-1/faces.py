def main():
    user_input = str(input("write something: "))
    print(convert(user_input))

def convert(str):
    result = str.replace(":)", "🙂")
    result = result.replace(":(", "🙁")
    return result

main()