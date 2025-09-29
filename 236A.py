def gender(name):
    word = list(name)
    duply = set(word)
    if len(duply) % 2 == 0:
        return "CHAT WITH HER!"
    else:
        return "IGNORE HIM!"

name = input().strip()
print(gender(name))