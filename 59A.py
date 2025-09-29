def wRoD(x):
    word = x
    nums = list(word)
    upper = 0
    lower = 0
    for i in nums:
        if i.islower():
            lower += 1
        else:
            upper += 1
    if upper <= lower:
        return word.lower()
    elif upper > lower:
        return word.upper()

x = input()
print(wRoD(x))