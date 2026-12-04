a = int(input())
b = int(input())
c = int(input())

maximum = max(a,b,c)
minimum = min(a,b,c)
middle = a + b + c - maximum - minimum 
print(maximum, middle, minimum, sep='\n') # Выводит три числа в порядке возрастания