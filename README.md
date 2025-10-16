# README.md — Console Notes App

##  Console Notes App

**Console Notes App** is a simple command-line application built with Python that allows users to create, view, and delete notes.  
It saves all notes locally in a JSON file so that your data is preserved between sessions.

---

## Features

-  **Add new notes** with a title and content  
-  **View existing notes** in a clean, numbered list  
-  **Delete notes** by selecting from the list  
-  **Persistent storage** using `notes.json` file  
-  Automatically creates the file if it doesn’t exist  

---

##  Project Structure
console_notes_app/
│
├── app.py # Main program logic
├── notes.json # Stores all user notes (auto-created)
└── README.md # Project documentation


---

## ️ Installation and Usage

###  Clone the repository or download the files
```bash
git clone https://github.com/AminBairamov/console_notes_app.git
cd console_notes_app

```

## Run the app

python app.py

# Example Run

--- Notes App ---
1. Add note
2. View notes
3. Delete note
4. Exit
Choose an option: 1
Enter note title: Good day
Enter note content: Today is a very good day
Note saved successfully!

--- Notes App ---
1. Add note
2. View notes
3. Delete note
4. Exit
Choose an option: 1
Enter note title: Good day
Enter note content: Today is a very good day
Note saved successfully!

# Technologies Used

Python 3.10+

json (built-in module for data storage)

os (for file existence checks)

# Example notes.json File

[
  {
    "title": "Good day",
    "content": "Today is a very good day"
  },
  {
    "title": "Shopping list",
    "content": "Milk, bread, and coffee"
  }
]

# Future Improvements

Add a search feature to find notes by keyword

 Add a timestamp for each note

 Add categories or tags

 Create a simple GUI version using Tkinter or PyQt

 Sync notes with a cloud service or API
 
# Author

# Amin Bairamov
# Email: bajramovamin52@gmail.com
# Github: https://github.com/AminBairamov

# License
This project is licensed under the MIT License.
You are free to use, modify, and distribute it with proper attribution.