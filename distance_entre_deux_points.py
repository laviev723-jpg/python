import math


x1 = float(input("entrer la valeur X1 :"))
y1 = float(input("enter la valeur Y1 :"))
x2 = float(input("enter la valeur X2 :")) 
y2 = float(input("enter la valeur Y2 :"))
distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
print(f"la distance est : {distance :.2f}" )


