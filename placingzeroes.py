num = list(map(int, input().split()))
i = 0  
for j in range(len(num)):
    if num[j] != 0:
        num[i], num[j] = num[j], num[i]
        i += 1
print(num)
