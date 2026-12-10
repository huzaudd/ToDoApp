def average_temperatures():
    file = open(f"files/data.txt")
    data = file.readlines()
    values = data[1:]
    values=[float(i) for i in values]
    average_local=sum(values)/len(values)
    return average_local

average = average_temperatures()
print(f"the average temperature is {average:.2f}")