def add_two_numbers() -> int:
    usr_input = input()

    nums = usr_input.split(',')

    return sum([int(num) for num in nums])



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
