# for row in range(1,6):
#   for number in range(1, row+1):
#     if number % 2 == 0:
#       print(number, end = " ")
#   print()

# for row in range(1, 6):
#   for number in range(1, row+1):
#     print(row, end = "")
#   print()

# for row in range(1,6):
#   for number in range(1, row+1):
#     print(number, end = "")
#   print()

# def two_sum(number):
#   target = int(input("Enter Target: "))
#   for i in range(0, len(number)):
#     for j in range(1, len(number)):
#       if number[i] + number[j] == target:
#         return i, j
# number = [2, 7, 11, 15]
# print(two_sum(number))

# def smallest_sum(number):
#   smallest_sum = number[0] + number[1]
#   first_number = number[0]
#   second_number = number[1]
#   for i in range(len(number)):
#     for j in range(i+1, len(number)):
#       addition = number[i] + number[j]
#       if addition < smallest_sum:
#         smallest_sum = addition
#         first_number = number[i]
#         seccond_number = number[j]
#   return f"{first_number} + {second_number} = {smallest_sum}"

# number = [2, 7, 1, 9, 3]
# print(smallest_sum(number))

# def second_largest_pair(number):
#   largest_pair_sum = number[0] + number[1]
#   second_largest_pair_sum = number[0] + number[1]
#   third_largest_pair_sum = number[0] + number[1]
#   largest_first = number[0]
#   largest_second = number[1]
#   second_first = number[0]
#   second_second = number[1]
#   third_first = 0
#   third_second = 0

#   for i in range(len(number)):
#     for j in range(i+1, len(number)):
#       addition = number[i] + number[j]
#       if addition > largest_pair_sum:
#         third_largest_pair_sum = second_largest_pair_sum
#         third_first = second_first
#         third_second = second_second
        
#         second_largest_pair_sum = largest_pair_sum
#         second_first = largest_first
#         second_second = largest_second

#         largest_pair_sum = addition
#         largest_first = number[i]
#         largest_second = number[j]

#       elif addition > second_largest_pair_sum:
#         third_largest_pair_sum = second_largest_pair_sum
#         third_first = second_first
#         third_second = second_second

#         second_largest_pair_sum = addition
#         second_first = number[i]
#         second_second = number[j]

#       elif addition > third_largest_pair_sum:
#         third_largest_pair_sum = addition
#         third_first = number[i]
#         third_second = number[j]
#   return f"{largest_first} + {largest_second} = {largest_pair_sum}\n{second_first} + {second_second} = {second_largest_pair_sum}\n{third_first} + {third_second} = {third_largest_pair_sum} "
# number = [4, 8, 2, 15, 6, 10]
# print(second_largest_pair(number))

# def count_number(numbers):
#   total = 0
#   above_average = 0
#   for num in numbers:
#     total += num
#   average =  total/len(numbers)
#   for num in numbers:
#     if num > average:
#       above_average += num
#   return f"Average: {average}\nAbove average: {above_average}"
# print(count_number([10, 20, 30, 40, 50]))

# def largest_number(number):
#   total = 0
#   largest_number = number[0]
#   for num in number:
#     total += num
#   average = total/len(number)
#   for num in number:
#     if num > average and num > largest_number:
#       largest_number = num
#   return f"Average: {average}\nlargest_number: {largest_number}"
# print(largest_number([10, 20, 30, 40, 50, 70, 90, 60]))

# def sum_of_numbers(numbers):
#   total = 0
#   smallest_above_average = numbers[0]
#   largest_above_average = numbers[0]
#   for num in numbers:
#     total += num
#   average = total/len(numbers)
#   for num in numbers:
#     if num > average:
#       smallest_above_average = largest_above_average
#       largest_above_average = num
#   return f"Average: {average}\nSmallest above average: {smallest_above_average}\nLargest above average: {largest_above_average}"  
# print(sum_of_numbers([10, 20, 30, 40, 50]))

# def largest_number(number):
#   largest = number[0]
#   position = 0
#   for index, num in enumerate(number):
#     if num > largest:
#       largest = num
#       position = index
#   return f"Largest: {largest}\nPosition: {position}"
# print(largest_number([10, 25, 7, 40, 18]))

# def smallest_number(number):
#   smallest = number[0]
#   position = 0
#   for index, num in enumerate(number):
#     if num < smallest:
#       smallest = num 
#       position = index
#   return f"Smallest: {smallest}\nPosition: {position}"
# print(smallest_number([25, 8, 40, 3, 15]))

# def specific_number(number):
#   position = 0
#   target = int(input("Enter Number: "))
#   for index, num in enumerate(number):
#     if num == target:
#       position = index
#       return f"Found: {target}\nPosition: {position}"
#   return f"{target} not found"
# print(specific_number([10, 25, 7, 40, 18]))

# def occurence(numbers, target):
#   total = 0
#   position = -1
#   for index, num in enumerate(numbers):
#     if num == target:
#       total += 1
#       if position == -1:
#         position = index
#   return f"First position: {position}\nTotal occurance: {total}"
# print(occurence([5, 10, 20, 10, 30, 10, 40], 10))

# def first_and_last_position(numbers, target):
#   position = []
#   for index, num in enumerate(numbers):
#     if num == target:
#       position.append(index)
#   first_position = position[0]
#   last_position = position[-1]
#   return f"First position: {first_position}\nLast position: {last_position}"
# print(first_and_last_position([5, 10, 20, 10, 30, 10, 40], 10))
        
# def most_frequent(number):
#   counts = {
#     10:0,
#     20:0,
#     30:0,
#     40:0
#   }
#   for num in number:
#     if num in counts:
#       counts[num] += 1
#   highest_count = 0
#   most_number = 0
#   for num in counts:
#     if counts[num] > highest_count:
#       highest_count = num
#       most_number = counts[num]
#   return f"Most frequent: {highest_count}\nOccurence: {most_number}"

# def most_frequent(number):
#   counts = {}
#   most_number, highest_count = 0, 0

#   for num in number:
#     counts[num] = counts.get(num, 0) + 1
#     if counts[num] > most_number:
#       highest_count = num
#       most_number = counts[num]

#   return f"Most frequent: {highest_count}\nOccurence: {most_number}"
# print(most_frequent([10, 20, 10, 30, 20, 10, 40, 20]))

# def least_frequent(numbers):
#   count = {}
#   least_freq, least_occur = -1, None

#   for num in numbers:
#     count[num] = count.get(num, 0) + 1


#   for key, value in count.items():
#     if value > least_freq:
#       least_freq = key
#       least_occur = value

#   return f"Least frequent: {least_freq}\nOccurences: {least_occur}"

# print(least_frequent([5, 8, 5, 2, 8, 5, 2, 9, 8, 2]))

# numbers = [2, 4, 6, 9, 11]
# for index, num in enumerate(numbers[:-1]):
#   print (numbers[index+1] - num)

# def check_gap(numbers):
#   for index, num in enumerate(numbers[:-1]):
#     if numbers[index+1] - num > 1:
#       return f"Gap found between {num} and {numbers[index+1]}" 
#   return f"No gap found"
# print(check_gap([1, 2, 3, 5, 6, 9]))
 
# def missing_number(numbers):
#   for index, num in enumerate(numbers[:-1]):
#     if numbers[index+1] - num != 1:
#       return num +1
# print(missing_number([20, 21, 22, 24, 25]))

def find_all_gaps(numbers):
  all = []
  for index, num in enumerate(numbers[:-1]):
    count = num
    while numbers[index+1] - count > 1:
      all.append(count+1)
      count += 1
  return all
print(find_all_gaps([1, 2, 5, 7, 8, 11]))

