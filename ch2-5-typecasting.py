#typecasting is used to find the data type of a given variable in python
a = 12 
b = 12.5
c = "harry"
d = 89.93013901
e = False
# here a,b,c,d are variables

x=type(a)
y=type(b)
z=type(c)
w=type(d)
v=type(e)

print(f"a's type={x}")
print(f"b's type={y}") 
print(f"c's type={z}")
print(f"d's type={w}")
print(f"e's type={v}")

#type conversion
f="3.14" # here f is float but we made it string by using ""
u=type(f)
print(f"we can convert float 3.14 into={u} by using str() function or double qoutation")

g="3.14" # here g is float but we made it string by using ""
t=type(float(g)) # now we turn string g into a float by using float() function
print(f"we convert string(3.14) into {t} by using float()")

h="3"
u=type(int(h))
print(f"we convert string 3 into {u} by using int() function")
# you cannot alphabet string into integer or float
i = "alu"
try:
    r = type(int(i))
    print(f"we convert string alu into {r} integer using int() function")
except ValueError:
    print("Cannot convert 'alu' to an integer — it's not a number.")

