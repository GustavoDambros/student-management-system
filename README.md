# 📚 Academic Management System (CLI)

A command-line interface (CLI) system developed for the **Computational Reasoning** course at **PUCPR**. 
This project implements a school management tool featuring interactive menus, full CRUD operations, and data persistence using JSON files.

## 🚀 Features

### 🗂 Full CRUD Management
- **Students**: Add, list, update, and delete students.
- **Teachers**: Manage faculty information.
- **Subjects**: Register and organize academic subjects.
- **Classes**: Create class groups linking teachers and subjects.
- **Enrollments**: Handle student registrations in specific classes.

### ⚙️ Technical Highlights
- ✔️ **Data Persistence**: All information is stored in local JSON files.
- ✔️ **Interactive CLI**: Easy-to-use numbered menus for navigation.
- ✔️ **Validation**: Prevents duplicated codes and handles invalid inputs.
- ✔️ **Error Handling**: Uses `try-except` blocks to ensure system stability.
- ✔️ **Clean Code**: Organized structure with reusable functions and documentation.

## 📂 Project Structure

```text
.
├── src/
│   └── main.py              # Main application logic
├── data/                    # Data storage (Auto-generated)
│   ├── students_list.json
│   ├── teachers_list.json
│   ├── subjects_list.json
│   ├── classes_list.json
│   └── enrollments_list.json
├── .gitignore
└── README.md
```

> **Note**: Files inside the `data/` folder are ignored by Git (via `.gitignore`) as they store user-generated data during execution. The system creates this folder automatically on its first run.

## ▶️ How to Run

1. **Prerequisites**: Make sure you have **Python 3.x** installed.

2. **Clone the repository**:

```bash
git clone [https://github.com/GustavoDambros/student-management-system.git](https://github.com/GustavoDambros/student-management-system.git)
cd student-management-system
```

3. **Run the application**:

```bash
python src/main.py
```

## 📦 Dependencies

This project uses **zero external libraries**. It relies solely on Python's built-in modules:

- `os`: For directory and path management.
- `json`: For data serialization and storage.

No `pip install` is required.

## 👤 Author

**Gustavo Henrique Dambros Teixeira** 🎓 Systems Analysis and Development Student @ PUCPR  
🔗 [LinkedIn](https://www.linkedin.com/in/gustavo-hdambros/)