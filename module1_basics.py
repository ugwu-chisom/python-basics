student_name = "CHISOM"
course_name = "introduction to AI"
print("___Variables___")
print(f"HELLO {student_name}, welcome to {course_name}!\n")

ai_tools = ["ChatGPT", "Midjourney","Gemini", "Cloude"]
print("___List___")
print(f"Here are some popular AI tools:{ai_tools}\n")

def greet_student(name):
    return f"Keep up the good work , {name}!"
print(greet_student(student_name))

print("___Loops___")
print("let's loop through the AI tools list:")
for tool in ai_tools:
    print(f"-Iam learning about {tool}")
    
print("\n--- Functions---")
print(greet_student(student_name))