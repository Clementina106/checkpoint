target = int(input("target: "))
def two_sum(numbers, target):
  for i in range(len(numbers)-1):
    for j in range(i+1, len(numbers)):
      if numbers[i] + numbers[j] == target:
        return numbers[i], numbers[j]
    

numbers = [2,7,11,15]
print(two_sum(numbers, target))
