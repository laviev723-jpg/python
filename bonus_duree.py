duree_seconde = int(input("Durée en seconde :"))
duree_heure = (duree_seconde // 3600)
reste = (duree_seconde % 3600)
duree_minute =(reste // 60)
duree1_seconde =(reste % 60)
print (f"{duree_heure} h {duree_minute:02d} m {duree1_seconde:02d} s")

       
