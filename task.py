import  re
x = input()
def foo(x):
    mail = r'^(\w+)@([a-zA-Z0-9]+)\.([a-zA-Z]{2,4})$'
    if re.fullmatch(mail, x):
        return True
    else:
        return False
print(foo(x))
