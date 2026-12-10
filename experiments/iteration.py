filenames = ["1.teetete", "2.tafsfasfas","3.tatsafasas"]
for i in range(len(filenames)):
    filenames[i] = filenames[i].replace('.', '-', 1)

print(filenames)