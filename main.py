
def fizz_buzz(n):
    if n%15 == 0:
        return "FizzBuzz"
    elif n%3 == 0:
        return "Fizz"
    elif n%5 == 0:
        return "Buzz"
    else:
        return str(n)
print(fizz_buzz(int(input())))

# a = 1
# b = 1
# goldennumber = 0
# t = 0
# end = 1000
# while t != end:
#   t += 1
#   c = b
#   b = a+b
#   a = c
# goldennumber = b/a
# print(goldennumber)



# answer = input("1+1=")

# if answer.isdecimal() and int(answer) == 2:
#     print("おもんな")
# else:
#     print("バカすぎ")

