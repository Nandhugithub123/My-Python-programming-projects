#Calculating simple interest using Arithmetic operation:
p=float(input("Enter your Amount:"))
t=float(input("Enter your time:"))
r=float(input("Enter your rate of interest:"))
si=(p*t*r)/100
Totalamount=p+si
print("Simple interest using Arithmetic Operators:")
print("Principle Amount:{}".format(p))
print("Time:{}".format(t))
print("Rate of interest:{}".format(r))
print("Simple interest:{}".format(si))
print("Total amount to pay:{}".format(Totalamount))