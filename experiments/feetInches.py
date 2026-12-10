feet_inches = input('enter feet and inches: ')

def parse(string):
    feet, inches = map(float, string.split())
    return feet, inches

def convert(feet, inches):
    return feet * 0.3048 + inches * 0.0254


def split_decimals(number):
    return f"{number:.2f}"

f, i = parse(feet_inches)

result = float(split_decimals(convert(f, i )))
print(result)

if result < 1 :
    print("kid is too small")
else :
    print("Kid can use the slide")