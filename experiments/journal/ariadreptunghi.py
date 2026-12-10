while True:
    try:
        width = float(input('enter the rectangle width: '))
        length = float(input('enter the rectangle length: '))
        if width == length:
            exit('this is a square')
        area = width * length
        print(area)
    except ValueError:
        print('Please insert a number')
        continue