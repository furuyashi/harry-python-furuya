#operators in python
#arithmetic operators: +,-,*,/
#assignment operator: =,+=,-=./=,*=
#comparison operator: ==,>,>=,<,!=(not equal to operator)
#logical operator: and(returns true if both condition is true),
#                  or(returns true if at least one condition is true),
#                  not(Reverses the Boolean value, that means If the expression is True, not makes it False
                                                             #If the expression is False, not makes it True)

#arithmetic operators: +,-,*,/
a=34
b=4
print("c=")
c=a+b # Here a,b are operands and + is a operator
print(c)

#assignment operators
a=4-2
print("a=")
print(a)
b=6
b+=3 #increament the value of b by 3 then assign it to b. Now b=6+3=9 and 9(result) stored to b location.
b+=3 #increament the value of b by 3 then assign it to b. Now b=9+3=12 and 12(result) stored to b location.
print("b=") 
b*=2 #Multiply the current value of b by 2, then assign the new value(b=12✖️2=24) to b
print ("b=")
print(b)
print("b=",b) # Using (,) for printing string and variable in a single line but it creates a space.    
print(f"b={b}") #Using f-string (f"string{variable}") for printing string and variable in a single line           
#comparison operator
d=8>8
print(f"8>8 is {d}")     
e=8>=8
print(f"8>=8 is {e}")      
f=5!=5
print(f"5!=5 is {f}")
g=5==5
print(f"5==5 is {g}")
#Logical operator: and,or,not
#Truth table of or
print(f"true or false is {True or False}")
print(f"false or true is {False or True}")
print(f"true or true is {True or True}")
print(f"False or False is {False or False}")

#truth table of and
print(f"true and false is {True and False}")
print(f"false and true is {False and True}")
print(f"true and true is {True and True}")
print(f"False and False is {False and False}")

#truth table of not
print(not(True))

h= not False
print(f"not False={h}")


age = 15
if not age >= 18: print("You are underage.")
    # age >= 18 is False, so not False becomes True, and the message is printed.


