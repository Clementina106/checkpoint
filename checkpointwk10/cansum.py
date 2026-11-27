def can_sum(nums, target, i=0):

    if target == 0:
      return True

    if i == len(nums):
      return False

print(can_sum([2, 4, 6, 10], 18))
print(can_sum([3, 5, 7], 12))