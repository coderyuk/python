nums = list(map(int, input("Enter numbers separated by space: ").split()))

print(nums)
lista = []
for index, num in enumerate(nums, start=1):
    if index == num:
        continue
    lista.append([index, num])
    
def func(*args):
    
