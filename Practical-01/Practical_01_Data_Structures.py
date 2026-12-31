"""Practical 01: Implementation of Various Data Structures in Python
Course: Python for Data Science
Environment: Python 3 / Google Colab

Run the file to execute the demonstrations in sequence.
"""

from collections import deque

# ====================================================================
# 1. Lists
# ====================================================================
# A list is ordered, mutable, and can contain duplicate values.
marks = [78, 85, 92, 67, 85]
print("Original list:", marks)

# Access and slicing
print("First mark:", marks[0])
print("Last two marks:", marks[-2:])

# Update, add and remove elements
marks[1] = 88
marks.append(90)
marks.insert(2, 81)
marks.remove(67)
print("After modifications:", marks)

# Useful operations
print("Number of values:", len(marks))
print("Highest mark:", max(marks))
print("Average mark:", round(sum(marks) / len(marks), 2))
print("Sorted marks:", sorted(marks))

# List comprehension: create a new list of marks >= 85
high_scores = [mark for mark in marks if mark >= 85]
print("Marks >= 85:", high_scores)

# ====================================================================
# 2. Tuples
# ====================================================================
# A tuple is ordered and immutable.
student = ("Aarav", 21, "Data Science")
print("Student tuple:", student)
print("Name:", student[0])
print("Course:", student[2])

# Tuple unpacking
name, age, programme = student
print(f"{name} is {age} years old and studies {programme}.")

# Tuple methods
scores = (72, 88, 91, 88, 76)
print("Scores:", scores)
print("Count of 88:", scores.count(88))
print("Index of 91:", scores.index(91))

# A one-element tuple requires a trailing comma
single_item = ("Python",)
print("One-element tuple:", single_item)

# ====================================================================
# 3. Dictionaries
# ====================================================================
# A dictionary stores data as key-value pairs.
student = {
    "roll_no": 101,
    "name": "Aarav",
    "branch": "Data Science",
    "marks": 86
}
print("Student record:", student)

# Access and update
print("Student name:", student["name"])
student["marks"] = 90
student["city"] = "Nagpur"

# Safe access using get()
print("Email:", student.get("email", "Not provided"))

# Iterate through key-value pairs
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary comprehension
squares = {number: number ** 2 for number in range(1, 6)}
print("Squares:", squares)

# ====================================================================
# 4. Sets
# ====================================================================
# A set stores unique elements and does not maintain positional indexing.
python_topics = {"list", "tuple", "dictionary", "set", "list"}
data_topics = {"array", "dataframe", "dictionary", "set"}

print("Python topics:", python_topics)
print("Data topics:", data_topics)

# Add and discard
python_topics.add("stack")
python_topics.discard("tuple")
print("Updated Python topics:", python_topics)

# Set operations
print("Union:", python_topics | data_topics)
print("Intersection:", python_topics & data_topics)
print("Difference:", python_topics - data_topics)
print("Symmetric difference:", python_topics ^ data_topics)

# Remove duplicates from a list
values = [10, 20, 10, 30, 20, 40]
unique_values = sorted(set(values))
print("Unique values:", unique_values)

# ====================================================================
# 5. Stack (LIFO)
# ====================================================================
# Stack follows LIFO: Last-In, First-Out.
# A Python list can be used for stack operations.
stack = []

def push(item):
    stack.append(item)
    print(f"Pushed: {item}")

def pop_item():
    if not stack:
        print("Stack underflow: the stack is empty.")
        return None
    item = stack.pop()
    print(f"Popped: {item}")
    return item

def peek():
    if not stack:
        print("Stack is empty.")
        return None
    return stack[-1]

push("Book A")
push("Book B")
push("Book C")
print("Current stack:", stack)
print("Top element:", peek())
pop_item()
print("Stack after pop:", stack)

# ====================================================================
# 6. Queue (FIFO)
# ====================================================================
# Queue follows FIFO: First-In, First-Out.
# deque provides efficient append and popleft operations.
from collections import deque

queue = deque()

def enqueue(item):
    queue.append(item)
    print(f"Enqueued: {item}")

def dequeue():
    if not queue:
        print("Queue underflow: the queue is empty.")
        return None
    item = queue.popleft()
    print(f"Dequeued: {item}")
    return item

def front():
    if not queue:
        print("Queue is empty.")
        return None
    return queue[0]

enqueue("Student 1")
enqueue("Student 2")
enqueue("Student 3")
print("Current queue:", list(queue))
print("Front element:", front())
dequeue()
print("Queue after dequeue:", list(queue))

# End of Practical 01
