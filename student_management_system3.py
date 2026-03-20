import tkinter as tk
from tkinter import messagebox

# -----------------------------
# DATA STRUCTURES
# -----------------------------

# Node for Linked List
class Node:
    def __init__(self, student):
        self.student = student
        self.next = None

# Linked List
class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, student):
        new_node = Node(student)
        if not self.head:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    def display(self):
        students = []
        temp = self.head
        while temp:
            students.append(temp.student)
            temp = temp.next
        return students

    def search(self, student_id):
        temp = self.head
        while temp:
            if temp.student["id"] == student_id:
                return temp
            temp = temp.next
        return None

    def delete(self, student_id):
        temp = self.head
        prev = None
        while temp:
            if temp.student["id"] == student_id:
                if prev:
                    prev.next = temp.next
                else:
                    self.head = temp.next
                return temp.student
            prev = temp
            temp = temp.next
        return None

# Stack for Undo
class Stack:
    def __init__(self):
        self.stack = []

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if self.stack:
            return self.stack.pop()
        return None

# -----------------------------
# APPLICATION LOGIC
# -----------------------------

records = LinkedList()
undo_stack = Stack()

def add_student():
    student = {
        "id": entry_id.get(),
        "name": entry_name.get(),
        "program": entry_program.get(),
        "year": entry_year.get()
    }
    records.add(student)
    messagebox.showinfo("Success", "Student Added")

def display_students():
    text_area.delete("1.0", tk.END)
    for s in records.display():
        text_area.insert(tk.END, f"{s}\n")

def search_student():
    student_id = entry_id.get()
    result = records.search(student_id)
    if result:
        messagebox.showinfo("Found", str(result.student))
    else:
        messagebox.showerror("Error", "Student Not Found")

def delete_student():
    student_id = entry_id.get()
    deleted = records.delete(student_id)
    if deleted:
        undo_stack.push(deleted)
        messagebox.showinfo("Deleted", "Student Deleted")
    else:
        messagebox.showerror("Error", "Student Not Found")

def undo_delete():
    student = undo_stack.pop()
    if student:
        records.add(student)
        messagebox.showinfo("Undo", "Delete Reversed")
    else:
        messagebox.showerror("Error", "Nothing to Undo")

def update_student():
    student_id = entry_id.get()
    node = records.search(student_id)
    if node:
        node.student["name"] = entry_name.get()
        node.student["program"] = entry_program.get()
        node.student["year"] = entry_year.get()
        messagebox.showinfo("Updated", "Student Updated")
    else:
        messagebox.showerror("Error", "Student Not Found")

# -----------------------------
# GUI DESIGN
# -----------------------------

root = tk.Tk()
root.title("Student Record System")
root.geometry("500x500")

tk.Label(root, text="Student ID").pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Program").pack()
entry_program = tk.Entry(root)
entry_program.pack()

tk.Label(root, text="Year").pack()
entry_year = tk.Entry(root)
entry_year.pack()

tk.Button(root, text="Add Student", command=add_student).pack(pady=5)
tk.Button(root, text="Display Students", command=display_students).pack(pady=5)
tk.Button(root, text="Search Student", command=search_student).pack(pady=5)
tk.Button(root, text="Update Student", command=update_student).pack(pady=5)
tk.Button(root, text="Delete Student", command=delete_student).pack(pady=5)
tk.Button(root, text="Undo Delete", command=undo_delete).pack(pady=5)

text_area = tk.Text(root, height=10)
text_area.pack()

root.mainloop()