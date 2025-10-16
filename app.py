import json
import os

NOTES_FILE = "notes.json"

def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    try:
        with open(NOTES_FILE, "r", encoding="utf-8") as file:
            content = file.read().strip()
            if not content:
                return []
            return json.loads(content)
    except json.JSONDecodeError:
        return []

def save_notes(notes):
    with open(NOTES_FILE, "w") as file:
        json.dump(notes, file, indent=4)

def add_note():
    title = input("Enter note title: ")
    content = input("Enter note content: ")
    notes = load_notes()
    notes.append({"title": title, "content": content})
    save_notes(notes)
    print("✅ Note added successfully!")

def view_notes():
    notes = load_notes()
    if not notes:
        print("No notes yet.")
        return
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note['title']}: {note['content']}")

def delete_note():
    notes = load_notes()
    view_notes()
    choice = int(input("Enter note number to delete: ")) - 1
    if 0 <= choice < len(notes):
        deleted = notes.pop(choice)
        save_notes(notes)
        print(f"🗑️ Deleted note: {deleted['title']}")
    else:
        print("❌ Invalid choice")

def main():
    while True:
        print("\n--- Notes App ---")
        print("1. Add note")
        print("2. View notes")
        print("3. Delete note")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            delete_note()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
