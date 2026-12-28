monnaie= int(input("monnaie a rendre :"))
billet50 = monnaie // 50
reste = monnaie % 50
print(f"billets de 50 : {billet50}")
billet20 = reste // 20 
reste = reste % 20
print(f"billets de 20 : {billet20}")
pieces10 = reste // 10
reste = reste % 10
print(f"pièces de 10 : {pieces10}")
pieces5 = reste // 5
reste = reste % 5
print(f"pièces de 5 : {pieces5}")
pieces2 = reste // 2
reste = reste % 2
print(f"pièces de 2 : {pieces2}")
pieces1 = reste // 1
print(f"pièces de 1 : {pieces1}")


      