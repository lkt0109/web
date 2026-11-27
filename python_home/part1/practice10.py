score = "50,15,86,10,56,19,101,04,76,90,-1,17,40,100,94,85,,61,09,75,91,,08,69,abc,12,69,28,31,72,39,48"

list = score.split(",")
result = []
error = []

for i in list:
    try:
        i = int(i)
        if i > 100 or i < 0:
            error.append(i)
            continue
        result.append(i)
    except ValueError: 
        error.append(i)

aaa = [i for i in result if i >= 60]

print(aaa)
print(error)