# Variables
# print(f"Hello") ichidagi f — bu f-string deb ataladi.

# Strings
first_name = 'Mirodil'
last_name = 'Mavlonov'
email = 'mirodil#gmail.com'
print(f"My name is {first_name}")

#Integers
age = 19
course = 2

print(f"I'm {age} years old")

#Float

gpa = 4.17
price = 11.11

print(f"The price is {price}")
print(f"My gpa is {gpa}")


# Boolean

is_student = True
is_married = False

print(f"Are you a student {is_student}")
print(f"Are you married {is_married}")


# Typecasting - bir qiymatni boshqa turga aylantirish
x = "25"
y = int(x)
print(y, type(y))


# input() — bu foydalanuvchidan qiymat kiritishni olish uchun ishlatiladigan funksiya.
#Foydalanuvchi klaviaturadan biror narsa yozadi → Python uni qabul qiladi.
# input har doim string qaytaradi

name = input('What is your name? ')
age = input('How old are you: ')


age = int(age)
age = age + 1

print(f"Hello {name}")
print(f"I'm {age} years old")

length = float(input('Enter the length: '))
width = float(input('Enter the width: '))

area = length * width

print(f"The area is {area} cm")