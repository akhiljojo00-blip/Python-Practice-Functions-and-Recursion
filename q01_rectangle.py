def rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter


print(rectangle(5, 3))

area, perimeter = rectangle(10, 4)
print(area, perimeter)