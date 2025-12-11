📁 File Organizer Automation 

A clean and efficient Python automation tool that organizes files into categorized folders based on file types. 
Includes a *Undo feature* that restores all files back to their original locations. 

🚀 Features 

- 📂 Automatically organizes files into: 
- Images 
- Documents 
- Videos 
- Music 
- Archives 
- Code 
- Others 

- 🔄 **Undo feature** 
-Restores every file to its original path 

- 🧠 Smart file-type detection 
- 📝 Movement logs for tracking changes 

🗃️ Project Structure 

File-Organizer/
│
├── organizer.py     # Organizes files based on extensions
├── undo.py          # Restores files using the log
├── .gitignore       # Excludes unnecessary files
└── README.md        # Documentation


⚙️ How It Works 

▶️ Organize Files Runs through the selected directory and automatically categorizes files based on extension.
python organizer.py

⏪ Undo Organization Reads the log file and moves everything back exactly where it was.
python undo.py


🛠️ Customization 

You can change the folder path in **organizer.py**:
SOURCE_FOLDER = r"C:\Users\YourName\Downloads"

📦 Installation 

1. Install Python (3.8+ recommended) 
2. Clone the repository:
git clone https://github.com/Shraavya-bhat/File-Organizer.git
3. Run the script from terminal --- 

⭐ Future Enhancements 
- GUI version (Tkinter) 
- Drag & drop folder selection 
- Duplicate file detector 
- Dashboard for logs and stats 

🤝 Contribute 

Feel free to fork, improve the script, and submit a pull request. 

❤️ Support 

If you like this project, please ⭐ star the repository!