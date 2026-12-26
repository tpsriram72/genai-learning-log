employee = {
    "name": "pavan",
    "role": "GenAI Engineer",
    "years": 6,
    "remote": True
}

print(employee["name"], employee["role"])

print(f"{employee["name"]} works as {employee["role"]} with {employee['years']} years of experience.")

employee["years"] = 7
employee["skills"] = ["Uipath", "Python", "RAG"]
print("remote" in employee)
print("manager" in employee)
print(len(employee.get("skills")))
print(employee.get("manager", "No manager assigned"))


for key, value in employee.items():
    print(key)