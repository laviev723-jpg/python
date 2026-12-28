import math


x1 = int(input("entrer la valeur X1 :"))
y1 = int(input("enter la valeur Y1 :"))
x2 = int(input("enter la valeur X2 :")) 
y2 = int(input("enter la valeur Y2 :"))
distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
print(f"la distance est : {distance :.2f}" )


