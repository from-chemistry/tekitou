def fizz_buzz(n,x,y):
    ans = ""
    if n%x == 0:
        ans = ans + "Fizz"
    if n%y == 0:
        ans = ans + "Buzz"
    if ans == "":
        return str(n)
    return ans
