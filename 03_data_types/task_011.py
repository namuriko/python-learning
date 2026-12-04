n = int(input())
a = n // 100
b = n // 10 % 10
c = n % 10

maximum = max(a, b, c)
minimum = min(a, b, c)

difference = maximum - minimum 

middle = a + b + c - maximum - minimum 

if difference == middle:
    print('Число интересное')
else:
    print('Число неинтересное') # Выводит, является ли число интересным 