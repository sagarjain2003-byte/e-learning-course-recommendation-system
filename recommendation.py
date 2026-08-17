
courses = {
    "Python": ["Data Science", "Machine Learning", "Python Projects"],
    "Data Science": ["Python", "Pandas", "Machine Learning"],
    "Machine Learning": ["Python", "Deep Learning", "Data Science"],
    "Deep Learning": ["Machine Learning", "Computer Vision", "NLP"],
    "Web Development": ["HTML CSS", "JavaScript", "Flask"],
    "Computer Vision": ["Deep Learning", "OpenCV", "Python"],
    "NLP": ["Python", "Machine Learning", "Deep Learning"],
    "Pandas": ["Python", "Data Science", "NumPy"],
    "NumPy": ["Python", "Pandas", "Data Science"],
    "Flask": ["Python", "Web Development", "HTML CSS"]
}



print("   E-LEARNING COURSE RECOMMENDATION")


print("\nAvailable Courses:")

for course in courses:
    print("-", course)

user_course = input("\nEnter a course you like: ")

# Find recommendations
if user_course in courses:

    print("\nRecommended Courses for you:")

    recommendations = courses[user_course]

    for i, course in enumerate(recommendations, 1):
        print(i, ".", course)

else:
    print("\nSorry! Course not found.")
    print("Please select a course from the available list.")

print("\nThank you for using the system!")
