import json

def load_data():
    try:
        with open("grades.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(data):
    with open("grades.json", "w") as f:
        json.dump(data, f)

def add_student(data):
    name = input("Enter student name: ").strip()
    if name in data:
        print("Student already exists.")
        return
    data[name] = []
    save_data(data)
    print("Student added.")

def add_grade(data):
    name = input("Enter student name: ").strip()
    if name not in data:
        print("Student not found.")
        return
    try:
        grade = float(input("Enter grade: "))
        data[name].append(grade)
        save_data(data)
        print("Grade added.")
    except ValueError:
        print("Invalid grade.")

def view_students(data):
    for name, grades in data.items():
        avg = sum(grades) / len(grades) if grades else 0
        print(f"{name}: Grades={grades}, Average={avg:.2f}")

def main():
    data = load_data()
    while True:
        print("\nMenu:")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View Students")
        print("4. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_student(data)
        elif choice == "2":
            add_grade(data)
        elif choice == "3":
            view_students(data)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()