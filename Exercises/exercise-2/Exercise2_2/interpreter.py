def main():
    calc = input("Enter ur calcualtion: ")
    print(calculator(calc))


def calculator(calculation):
    splitted = calculation.split(" ")
    if splitted[1] == "+":
        calculation = int(splitted[0]) + int(splitted[2])
    elif splitted[1] == "-":
        calculation = int(splitted[0]) - int(splitted[2])
    elif splitted[1] == "*":
        calculation = int(splitted[0]) * int(splitted[2])
    elif splitted[1] == "/":
        if int(splitted[2]) == 0:
            return "Division by zero is not allowed"
        else:
            calculation = int(splitted[0]) / int(splitted[2])
    return f"{calculation:.1f}"

if __name__ == "__main__":
    main()



