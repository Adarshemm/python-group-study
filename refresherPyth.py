#Variables and data types
strSave = "collab"
yrsOfExp = 9.2
lrnPythn = True

print(strSave, yrsOfExp, lrnPythn)
print(type(yrsOfExp))
print(type(lrnPythn))

#Conditions
score = 75

if score >= 70:
    print("Great work!")
elif score >= 50:
    print("You passed.")
else:
    print("Keep practising.")

#Lists
topics = ["variables", "conditions", "loops"]

topics.append("lists")
print(topics)
print(topics[0])

#Loop
for topic in topics:
    print(f"Today I will study: {topic}")

    if topic == "conditions":
     break

#Loops
for number in range(1, 6):
    print(number)

#Dictonaries
student = {
    "name": "Adarsh",
    "course": "Python Group Study",
    "completed_topics": 3
}

print(student["name"])
student["completed_topics"] += 1
print(student)

#Sets
languages = {"Python", "Java", "Python", "C++", "Java"}
print(languages)