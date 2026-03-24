#String is a data type in python.String is a sequence of characters enclosed in qoutes.
#We can write string in 3 ways: single qoute string: 'harry'
#                               double qoute string: "harry"
#          triple qoute string for multiline string: '''harry'''
#string slicing
a="ABCDE" # Here we have 5 slices/indexes.So index length is 5. For index counting here H(0/-5),a(1/-4),r(2/-3)r(3/-2),y(4/-1)
print(f"index 0 upto not including 3 will print [{a[0:3]}] 3 indexes. Will not print ABCD")  #variable[1st index:last index] extracts a substring starting from index 0 up to but not including last index.
print(f"print first 4 indexes in 1st way=[{a[0:4]}]")
print(f"print first 4 indexes in 2nd way=[{a[-1:-5]}]")


      