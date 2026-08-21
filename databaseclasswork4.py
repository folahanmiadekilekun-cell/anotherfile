# print numbers from 500, print out the odd numbers, multiply by 2, start printing from 5

numbers = list(range(1, 500))
print()
# print()
for n in numbers:
    if not n%2==0:
     print(n * 2)
    for n in numbers:
     if n >= 5:
       print(n)




