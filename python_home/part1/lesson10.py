def clean_quantities(raw_values):
    valid, errors = [], []
    for raw in raw_values:
        try:
            value = int(raw)
            if not 1 <= value <= 100:
                raise ValueError("range")
            valid.append(value)
        except ValueError:
            errors.append(raw)
    return valid, errors

values, errors = clean_quantities(["2", "bad", "0", "3", "102"])
totals = [quantity * 8000 for quantity in values]
report = {str(i + 1): value for i, value in enumerate(totals)}
print(values, errors)
print(report, sum(totals))





# values = [2, 3, 0]
# totals = [n * 8000 for n in values if n > 0]
# report = {str(i + 1): v for i, v in enumerate(totals)}


# try:
#     quantity = int("abc")
# except ValueError:
#     print("정수를 입력하세요")

# print(totals)
# print(report)


# quantity = int("")