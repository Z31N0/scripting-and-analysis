def main():
    fraction = input("Fraction X/Y: ")
    print(fuel(fraction))

def fuel(fraction):
    try:
        x, y = fraction.split("/")
        x, y = int(x), int(y)

        if y == 0:
            return "Division by zero is not allowed"
        if x > y:
            return "Invalid fraction"

        percentage = round((x / y) * 100)

        if percentage <= 1:
            return "E"
        elif percentage >= 99:
            return "F"
        else:
            return f"{percentage}%"

    except ValueError:
        return "Invalid input"
    except ZeroDivisionError:
        return "Division by zero is not allowed"

if __name__ == "__main__":
    main()