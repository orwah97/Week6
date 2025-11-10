class ComputerNode:
def __init__(self, pc):
self.pc = pc
self.next = None
#table=student computer=course
# Node for students
class TableNode:
def __init__(self, name):
self.name = name
self.computer = None # Each student has their own course list
self.next = None

# Linked list for students
class TableList:
def __init__(self):
self.head = None

def add_tables(self, name):
new_table = TableNode(name)
if self.head is None:
self.head = new_table
else:
temp = self.head
while temp.next:
temp = temp.next
temp.next = new_table

def find_table(self, name):
temp = self.head
while temp:
if temp.name == name:
return temp
temp = temp.next
return None

def add_computer(self, name, pc):
table = self.find_table(name)
if table is None:
print(f"Table named {name} was not found.")
return
new_computer = ComputerNode(pc)
if table.computer is None:
table.computer = new_computer
else:
temp = table.computer
while temp.next:
temp = temp.next
temp.next = new_computer

def display(self):
temp_table = self.head
while temp_table:
print(f" table: {temp_table.name}")
if temp_table.computer is None:
print(" No computer added yet.")
else:
temp_computer = temp_table.computer
print(f" computer: {temp_computer.pc}")
temp_table = temp_table.next




# -------------------------
# Example usage
# -------------------------
tables = TableList()

# Add table
tables.add_tables("A")
tables.add_tables("B")

# Add computer
tables.add_computer("A", "a")
tables.add_computer("A", "b")
tables.add_computer("B", "k")

# Display all
tables.display()
