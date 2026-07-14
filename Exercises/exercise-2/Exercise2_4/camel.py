import re
def main():
    camel_case = input("Enter a name in CamelCase: ")
    print(camel_to_snake(camel_case))

def camel_to_snake(camel_case):
    snake_case = re.sub(r'([A-Z])', r'_\1', camel_case).lower()
    return snake_case

if __name__ == "__main__":
    main()