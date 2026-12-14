numbers = [14, 3, 27, 8, 42, 11, 5]

count = 0
total = 0
minimum = numbers[0]
maximum = numbers[0]

for num in numbers:
    count += 1
    total += num
    if num < minimum:
        minimum = num
    if num > maximum:
        maximum = num

average = total / count

print("Кількість:", count)
print("Сума:", total)
print("Мінімум:", minimum)
print("Максимум:", maximum)
print("Середнє:", average)

left = 0
right = count - 1

while left < right:
    temp = numbers[left]
    numbers[left] = numbers[right]
    numbers[right] = temp
    left += 1
    right -= 1

print("Перевернутий список:", numbers)
