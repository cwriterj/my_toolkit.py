# my_toolkit

def calculate_average(numbers):
    """"Takes a list of numbers, returns the average. Returms 0 if the list is empty"""
    if numbers:
        return sum(numbers) / len(numbers)
    else:
        return 0
    
def find_max_and_min(numbers):
    """"Takes a list of numbers, returns tuple."""
    if numbers:
        max_value = numbers[0]
        min_value = numbers[0]
        
        for num in numbers:
            if num > max_value:
                max_value = num
            if num < min_value:
                min_value = num

def count_occurences(items, target):
    """"Takes a list and a target value, returns how many time target appears in list."""
    
    numbers = [85, 92, 78, 95, 88, 70, 93]
   
def is_palindrome(text):
    """"Takes a string and returns True, if it reads the same way forward and backward."""
    return text == text[::-1]

def create_report(title, scores):
    """"Takes a report title and a list of scores. Uses calculate_average and find_max_and_min internally."""
    return()

if __name__ == "_main_":
    # Test each function
    test_scores = [85, 92, 78, 95, 88, 70, 93]

print(f"Average: {calculate_average(test_scores)}")
print(f"Max/Min: {find_max_and_min(test_scores)}")
print(f"Count of 85: {count_occurrences(test_scores, 85)}")
print(f"'racecar' palindrome: {is_palindrome('racecar')}")
print(f"'hello' palindrome: {is_palindrome('hello')}")
print()
print(create_report("Class Scores", test_scores))
