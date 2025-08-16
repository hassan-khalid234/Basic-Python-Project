import json
import os

# ANSI Color codes (works on most terminals)
class Colors:
    # Text colors
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BRIGHT = '\033[1m'
    
    # Background colors
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    # Reset
    RESET = '\033[0m'
    END = '\033[0m'

def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print a colorful header"""
    print(f"\n{Colors.BG_BLUE}{Colors.WHITE}{'='*50}")
    print(f"{Colors.BG_BLUE}{Colors.WHITE}    🎓 STUDENT GRADE MANAGEMENT SYSTEM 🎓    ")
    print(f"{Colors.BG_BLUE}{Colors.WHITE}{'='*50}{Colors.RESET}\n")

def print_separator():
    """Print a decorative separator"""
    print(f"{Colors.CYAN}{'─' * 50}{Colors.RESET}")

def load_data():
    """Load student data from JSON file"""
    try:
        with open("grades.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"{Colors.YELLOW}📂 No existing data file found. Starting fresh!{Colors.RESET}")
        return {}

def save_data(data):
    """Save student data to JSON file"""
    with open("grades.json", "w") as f:
        json.dump(data, f, indent=2)

def add_student(data):
    """Add a new student to the system"""
    print(f"\n{Colors.BG_GREEN}{Colors.WHITE} ADD NEW STUDENT {Colors.RESET}")
    print_separator()
    
    name = input(f"{Colors.CYAN}👤 Enter student name: {Colors.RESET}").strip()
    
    if not name:
        print(f"{Colors.RED}❌ Name cannot be empty!{Colors.RESET}")
        return
    
    if name in data:
        print(f"{Colors.YELLOW}⚠️  Student '{name}' already exists!{Colors.RESET}")
        return
    
    data[name] = []
    save_data(data)
    print(f"{Colors.GREEN}✅ Student '{name}' added successfully!{Colors.RESET}")

def add_grade(data):
    """Add a grade for an existing student"""
    print(f"\n{Colors.BG_BLUE}{Colors.WHITE} ADD GRADE {Colors.RESET}")
    print_separator()
    
    if not data:
        print(f"{Colors.RED}❌ No students found! Please add a student first.{Colors.RESET}")
        return
    
    name = input(f"{Colors.CYAN}👤 Enter student name: {Colors.RESET}").strip()
    
    if name not in data:
        print(f"{Colors.RED}❌ Student '{name}' not found!{Colors.RESET}")
        return
    
    try:
        grade = float(input(f"{Colors.CYAN}📝 Enter grade (0-100): {Colors.RESET}"))
        
        if grade < 0 or grade > 100:
            print(f"{Colors.YELLOW}⚠️  Grade should be between 0 and 100!{Colors.RESET}")
            return
        
        data[name].append(grade)
        save_data(data)
        print(f"{Colors.GREEN}✅ Grade {grade} added for '{name}'!{Colors.RESET}")
        
    except ValueError:
        print(f"{Colors.RED}❌ Invalid grade! Please enter a number.{Colors.RESET}")

def get_grade_color(average):
    """Return appropriate color based on grade average"""
    if average >= 90:
        return Colors.GREEN  # Excellent
    elif average >= 80:
        return Colors.CYAN   # Good
    elif average >= 70:
        return Colors.YELLOW # Average
    elif average >= 60:
        return Colors.MAGENTA # Below Average
    else:
        return Colors.RED    # Poor

def get_grade_emoji(average):
    """Return emoji based on grade average"""
    if average >= 90:
        return "🏆"  # Excellent
    elif average >= 80:
        return "😊"  # Good
    elif average >= 70:
        return "😐"  # Average
    elif average >= 60:
        return "😕"  # Below Average
    else:
        return "😟"  # Poor

def view_students(data):
    """Display all students and their grades"""
    print(f"\n{Colors.BG_MAGENTA}{Colors.WHITE} STUDENT RECORDS {Colors.RESET}")
    print_separator()
    
    if not data:
        print(f"{Colors.YELLOW}📭 No students found! The system is empty.{Colors.RESET}")
        return
    
    print(f"{Colors.WHITE}{Colors.BRIGHT}{'Student Name':<20} {'Grades':<25} {'Average':<10} {'Status'}{Colors.RESET}")
    print(f"{Colors.CYAN}{'─' * 70}{Colors.RESET}")
    
    for name, grades in data.items():
        if grades:
            average = sum(grades) / len(grades)
            grade_color = get_grade_color(average)
            grade_emoji = get_grade_emoji(average)
            grades_str = ", ".join([f"{g:.1f}" for g in grades])
        else:
            average = 0
            grade_color = Colors.WHITE
            grade_emoji = "📝"
            grades_str = "No grades yet"
        
        print(f"{Colors.WHITE}{name:<20} {Colors.BLUE}{grades_str:<25} "
              f"{grade_color}{average:>6.2f}   {grade_emoji}{Colors.RESET}")
    
    print(f"{Colors.CYAN}{'─' * 70}{Colors.RESET}")
    print(f"{Colors.WHITE}Total Students: {Colors.GREEN}{len(data)}{Colors.RESET}")

def show_menu():
    """Display the main menu"""
    print(f"\n{Colors.BG_CYAN}{Colors.WHITE} MAIN MENU {Colors.RESET}")
    print(f"{Colors.GREEN}1.{Colors.RESET} {Colors.WHITE}Add Student     {Colors.GREEN}👤{Colors.RESET}")
    print(f"{Colors.BLUE}2.{Colors.RESET} {Colors.WHITE}Add Grade       {Colors.BLUE}📝{Colors.RESET}")
    print(f"{Colors.MAGENTA}3.{Colors.RESET} {Colors.WHITE}View Students   {Colors.MAGENTA}📊{Colors.RESET}")
    print(f"{Colors.RED}4.{Colors.RESET} {Colors.WHITE}Exit            {Colors.RED}🚪{Colors.RESET}")
    print_separator()

def main():
    """Main program loop"""
    print(f"{Colors.GREEN}🚀 Starting Grade Management System...{Colors.RESET}")
    data = load_data()
    
    while True:
        clear_screen()
        print_header()
        show_menu()
        
        choice = input(f"{Colors.YELLOW}🎯 Enter your choice (1-4): {Colors.RESET}").strip()
        
        if choice == "1":
            add_student(data)
        elif choice == "2":
            add_grade(data)
        elif choice == "3":
            view_students(data)
        elif choice == "4":
            print(f"\n{Colors.GREEN}👋 Thanks for using Grade Management System!{Colors.RESET}")
            print(f"{Colors.CYAN}🎓 Keep learning and stay awesome! 🎓{Colors.RESET}\n")
            break
        else:
            print(f"{Colors.RED}❌ Invalid choice! Please enter 1, 2, 3, or 4.{Colors.RESET}")
        
        if choice in ["1", "2", "3"]:
            input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")

if __name__ == "__main__":
    main()