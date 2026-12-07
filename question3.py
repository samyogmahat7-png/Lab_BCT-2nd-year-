x=int(input("Enter a number : "))
y=int(input("Enter another number : "))

if x>0 and y>0:
    print("It lies in first quadrant")
elif x<0 and y>0:
    print("It lies in second quadrant")
elif x<0 and y<0:
    print("It lies in third quadrant")
elif x>0 and y<0:
    print("It lies in fourth quadrant")
elif x==0 and y!=0:
    print("It lies on y-axis")
elif x!=0 and y==0:
    print("It lies on x-axis")
else:
    print("It lies at the origin")