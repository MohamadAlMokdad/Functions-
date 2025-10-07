#finding Factorial
def factorial(n):
    total = 1
    for i in range(1, n + 1):
        total *= i
    return total

#finding max in a list
def find_max(numbers):
  biggest = numbers[0]
  for i in numbers:
    if i > biggest:
      biggest = i
  return biggest

