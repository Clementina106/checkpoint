def reverse_stack(stack):
  if len(stack) <= 1:
    return stack
  top = stack.pop(0)
  reverse_stack(stack)
  stack.append(top)
  return stack
print(reverse_stack([1,2,3,4,5]))