class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuf", "Ravenclauw", "Slytherin"]:
            raise ValueError("Incorrect House")
        self.name = name
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} of house {self.house}"
    
    def charm(self):
        match self.patronus:
            case "Stag":
                return "🐴"
            case "Otter":
                return "🦦"
            case "Jack Russell terrier":
                return "🐶"
            case _:
                return "🪄"

def main():
    student = get_student()
    print(type(student))
    if student.name == "Padma":
        student.house = "Ravenclauw"
    print(student.charm())

def get_student():
    name =  input("Enter your name: ")
    house = input("Enter your house: ")
    patronus = input("Enter your patronus: ")
    return Student(name, house, patronus)

if __name__ == "__main__":
    main()