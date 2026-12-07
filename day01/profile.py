name = "Taraka Pavan Sriram"
experience = 4.5
target_role = "GenAI"
skills = ["python","cloud","git"]
is_job_ready = False

print(type(name))
print(type(experience))
print(type(target_role))
print(type(skills))
print(type(is_job_ready))

skills.append("DocumentAI")

print(len(skills))

print(f"My Self {name}, My target role is {target_role}, total number of skilss i have are {len(skills)}.")