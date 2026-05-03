class Folder:
    def __init__(self, name):
        self.name = name
        self.contents = [] # Can hold files or other Folders

    def add_item(self, item):
        self.contents.append(item)

    def list_contents(self, indent=0):
        # Print current folder
        print(" " * indent + f"Folder: {self.name}")
        
        # Recursive Case: If an item is another Folder, call its list_contents
        for item in self.contents:
            if isinstance(item, Folder):
                item.list_contents(indent + 4) # Self-reference
            else:
                print(" " * (indent + 4) + f"File: {item}")

# --- Usage ---
# Create structure: Root -> Subfolder -> Sub-subfolder
root = Folder("Home")
documents = Folder("Documents")
photos = Folder("Photos")
vacation = Folder("Vacation_2025")

# Build the hierarchy
root.add_item(documents)
root.add_item(photos)
root.add_item("notes.txt")
photos.add_item(vacation)
vacation.add_item("beach.jpg")

# Print the hierarchy
root.list_contents()
