items = {}  # Dictionary to store grocery items and counts
def main():
    global items
    while True:
        try:
            item = input("Enter item to buy (Ctrl+Z to exit): ").upper()
            grocery_list(item)
        except EOFError:
            for item in sorted(items):
                print(f"{items[item]} {item}")
            break

def grocery_list(item):
    global items
    if item in items:
        items[item] += 1
    else:
        items[item] = 1

if __name__ == "__main__":
    main()

