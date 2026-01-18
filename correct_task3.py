# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.

def average_valid_measurements(values):
    if not values:
        return 0.0
    total = 0.0
    count = 0

    for v in values:
        try:
           
           if v is not None:
            total += float(v)
            count += 1
        except (TypeError, valueError):
           continue #ignore invalid entries safely
    if count == 0:
       return 0.0


    return total / count