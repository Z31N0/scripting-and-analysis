import sys

def main():
    if len(sys.argv) == 4:
        print(calculator(int(sys.argv[1]),sys.argv[2],int(sys.argv[3])))
    else:
        print("Usage: python exercise-7.py <Num1> <+,-,'*' or /> <Num2>")

def calculator(n1,c,n2):
    if c == "+":
        calculation = n1 + n2
    elif c == "-":
        calculation = n1 - n2
    elif c == "*":
        calculation = n1 * n2
    elif c == "/":
        if n2 == 0:
            return "Division by zero is not allowed"
        else:
            calculation = n1 / n2
    return f"{calculation:.1f}"

main()


