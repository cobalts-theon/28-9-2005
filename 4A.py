def even_divide(num):
    if num > 2 and num % 2 == 0:
        return "YES"
    else:
        return "NO"

num = int(input())
print(even_divide(num))