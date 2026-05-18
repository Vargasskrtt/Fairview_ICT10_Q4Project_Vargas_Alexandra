# A classmate here means one student in Grade 10. 
# Each one has a name, a section, and a favorite subject so we can describe them clearly.
class Classmate:
    def __init__(self, name, section, favorite_subject):
        # When we put a classmate, we keep their details stored inside the object. 
        # This way, we can easily use their information later without retyping it.
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    def introduce(self):
        # This method lets the classmate "speak" by giving a short introduction. 
        # It combines their details into one friendly sentence.
        return f"Hi! I am {self.name} from {self.section}. My favorite subject is {self.favorite_subject}."


# We begin with 5 classmates already in the list. 
# This gives the program something to show right away before the user adds more.
classmates = [
    Classmate("Cristine", "Emerald", "Social Studies"),
    Classmate("Cristiano", "Ruby", "Science"),
    Classmate("Sofia", "Sapphire", "English"),
    Classmate("Aurora", "Topaz", "Math"),
    Classmate("Vivian", "Emerald", "History")
]

# This part goes through the list of classmates one by one. 
# It prints out each introduction so we can see all of them together.
print("Classmate List:\n")
for mate in classmates:
    print(mate.introduce())

# It collects the name, section, and favorite subject from the keyboard.
print("\n--- Add a New Classmate ---")
name = input("Enter name: ")
section = input("Enter section (Emerald/Ruby/Sapphire/Topaz): ")
favorite_subject = input("Enter favorite subject (Filipino/English/Math/Values Education/Physical Education/Social Studies/T.L.E/ICT/CAT): ")

# This makes a new classmate object using the details the user typed. 
# It’s then added to the list so the new student becomes part of the group.
new_classmate = Classmate(name, section, favorite_subject)
classmates.append(new_classmate)

# the program shows the updated list. 
# This showsthe new classmate was added successfully and is now included with the others.
print("\nUpdated Classmate List:\n")
for mate in classmates:
    print(mate.introduce())
