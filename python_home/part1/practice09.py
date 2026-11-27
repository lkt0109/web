import json

class_a = {"korean", "math", "science"}
class_b = {"english", "math", "science", "history"}

print("전체:", class_a | class_b)
print("공통:", class_a & class_b)
print("A반:", class_a - class_b)
print("B반:", class_b - class_a)

all_class = []

for a in class_a | class_b:
    all_class.append(a)

print(all_class)

my_class = {"name": "Lee", "class": "computer"}
temp = json.dumps(my_class, ensure_ascii=False)
print(json.loads(temp)["class"])

