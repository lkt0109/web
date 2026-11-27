total_even = 0
for number in range(1, 11):
    if number % 2 != 0:
        continue
    total_even += number
print("짝수 합:", total_even)
print("------------------------------")


total_odd = 0
for number in range(1, 11):
    if number % 2 == 0:
        continue
    total_odd += number
print("홀수 합:", total_odd)
print("------------------------------")


print("짝수")
print_even = 0
while print_even < 10:
    print_even += 1
    if print_even % 2 != 0:
        continue
    print(print_even)
print("------------------------------")


print("홀수")
print_odd = 0
while print_odd < 10:
    print_odd += 1
    if print_odd % 2 == 0:
        continue
    print(print_odd)