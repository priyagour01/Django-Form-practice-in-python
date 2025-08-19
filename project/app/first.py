x = 'priya gour'
x = x.replace(' ','')
print(x)

print(x.isalpha())
x = input("enter any num")
if(x.replace(' ','')).isalpha():
    if len(x) < 3:
        print(' must be greater then 3 charactors')
    elif (len(x)>20):
        print(' must be less then 20 charactors')
    elif (len(x)>=3 and len(x)<=20):
        print("Given string in valid name")
else:
    print("Please enter only charactors")
    

l = [[1,2,3],[['a','b','c'],5,6]]
# print(l[1])
# print(l[1][0])
# print(l[1][1])
# print(l[1][2])

print(l[1][0][1])
