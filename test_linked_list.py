from structures.linked_list import LinkedList

logs = LinkedList()

logs.append(
    "08:00",
    "Bambang",
    "Andi"
)

logs.append(
    "08:05",
    "Deni",
    "Bambang"
)

logs.append(
    "08:10",
    "Rudi",
    "Bambang"
)

print("===== LOG VOTING =====")

logs.display()

print()

print(
    "Total Log:",
    logs.count()
)