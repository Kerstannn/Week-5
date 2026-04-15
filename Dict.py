# dictionaries are used to store data values in key:value pairs.

student = {" Name ": " Kerstan ", "Age": 19}
print(student[" Name "])


# zip() combines 2 assigned variables

names = [" Kerstan ", " Chance "]
scores = [80, 90]

for n,s in zip(names, scores): # "n" is the names variable and the "s" is the scores variable
    print(n,s)