

name = "xxx"
age = 20
mark = 85.5
passed = True

print("Name:", name)
print("Age:", age)
print("Mark:", mark)
print("Passed:", passed)


a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)


num = int(input("Enter a number: "))
print("Your number is:", num)


if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


print("For Loop:")
for i in range(1, 6):
    print(i)


print("While Loop:")
i = 1
while i <= 5:
    print(i)
    i += 1


fruits = ["Apple", "Mango", "Orange"]
print("Fruits:", fruits)
fruits.append("Banana")
print("Updated List:", fruits)


message = "hello python"
print("Uppercase:", message.upper())
print("Title:", message.title())
print("Length:", len(message))


for i in range(1, 6):
    if i == 3:
        continue
    if i == 5:
        break
    print("Value:", i)

while True:
    text = input("Say something (type bye to exit): ")
    if text.lower() == "bye":
        print("Goodbye!")
        break
    print("Hello! You said:", text)
