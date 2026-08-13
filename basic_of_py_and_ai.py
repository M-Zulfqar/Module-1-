"""Basic Python and AI concepts for Module 1."""

# 1. Variables and basic data types
name = "Ali"
age = 20
height = 5.8
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student:", is_student)

# 2. Arithmetic operations
num1 = 10
num2 = 3
print("\nArithmetic examples:")
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)

# 3. String operations
message = "Hello, Python!"
print("\nString example:")
print(message.upper())
print(message.lower())
print(message.split(","))

# 4. List and dictionary
skills = ["Python", "AI", "Machine Learning", "Data Analysis"]
student = {
    "name": name,
    "age": age,
    "skills": skills
}

print("\nStudent details:")
print(student)
print("Skills:", skills)

# 5. Conditional statements
if age >= 18:
    print("\nYou are an adult.")
else:
    print("\nYou are underage.")

# 6. Loop example
print("\nLoop through skills:")
for skill in skills:
    print("-", skill)

# 7. Functions

def greet(person_name):
    return f"Hello, {person_name}! Welcome to Python and AI."


def recommend_course(score):
    if score >= 80:
        return "AI"
    elif score >= 60:
        return "Python"
    else:
        return "Practice more and try again"


print("\nFunction result:")
print(greet(name))
print("Recommended course:", recommend_course(85))

# 8. Simple AI-style logic
# In AI, decisions are often based on rules and data.
# Here is a tiny example of a rule-based model.

def ai_decision(email_subject):
    if "urgent" in email_subject.lower():
        return "Priority email"
    elif "meeting" in email_subject.lower():
        return "Schedule meeting"
    else:
        return "Normal email"


print("\nAI-style decision:")
print(ai_decision("Urgent meeting request"))
print("Program finished successfully.")
