# 🎓 Student Grade Management System

A colorful and interactive Python program to manage student grades with a beautiful terminal interface!

## ✨ Features

- **Colorful Interface**: Beautiful terminal colors using ANSI escape codes
- **Add Students**: Easily add new students to the system
- **Grade Management**: Add grades for existing students with validation
- **Visual Feedback**: Color-coded grades based on performance levels
- **Data Persistence**: Saves data to JSON file automatically
- **Input Validation**: Prevents invalid inputs and provides helpful error messages
- **Performance Indicators**: Emojis and colors show student performance at a glance

## 🎨 Color Coding

- 🏆 **Green (90-100)**: Excellent performance
- 😊 **Cyan (80-89)**: Good performance  
- 😐 **Yellow (70-79)**: Average performance
- 😕 **Magenta (60-69)**: Below average
- 😟 **Red (0-59)**: Needs improvement

## 🚀 How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/grade-management-system.git
   ```

2. Navigate to the project directory:
   ```bash
   cd grade-management-system
   ```

3. Run the program:
   ```bash
   python grade_manager.py
   ```

## 📋 Requirements

- **Python 3.x** (No external libraries required!)
- **Terminal with ANSI color support** (Most modern terminals)

## 💻 Compatibility

- ✅ **Windows 10+** (Command Prompt, PowerShell)
- ✅ **macOS** (Terminal)
- ✅ **Linux** (All major distributions)
- ✅ **GitHub Codespaces**
- ✅ **VS Code Terminal**

## 🎯 Usage

1. **Add Student**: Create new student records
2. **Add Grade**: Input grades for existing students (0-100 scale)
3. **View Students**: See all students with their grades and averages
4. **Exit**: Save and close the program

## 📁 File Structure

```
grade-management-system/
│
├── grade_manager.py    # Main program file
├── grades.json         # Data storage (auto-generated)
└── README.md          # This file
```

## 🎓 Learning Journey

This project was created as part of learning Python basics, transforming a simple text-based program into a colorful, user-friendly application. It demonstrates:

- File I/O operations with JSON
- Input validation and error handling
- Terminal interface design
- Data structure manipulation
- Code organization and documentation

## 📸 Screenshots

### Main Menu
```
==================================================
    🎓 STUDENT GRADE MANAGEMENT SYSTEM 🎓    
==================================================

 MAIN MENU 
1. Add Student     👤
2. Add Grade       📝
3. View Students   📊
4. Exit            🚪
──────────────────────────────────────────────────
```

### Student Records View
```
 STUDENT RECORDS 
──────────────────────────────────────────────────
Student Name         Grades                    Average    Status
──────────────────────────────────────────────────────────────────────
Alice                95.0, 88.0, 92.0           91.67   🏆
Bob                  76.0, 82.0                 79.00   😐
Charlie              No grades yet                0.00   📝
──────────────────────────────────────────────────────────────────────
Total Students: 3
```

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

**Happy Coding! 🚀** 

*Made with ❤️ while learning Python*