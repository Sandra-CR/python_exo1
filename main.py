from app.utils import *

def main():
    # 1. Ajout des variables
    nom_boutique: str = "ChossettZ"
    produit: str = "chaussettes"
    prix_unitaire: float = 5.99
    quantite_stock: int = 20
    tva: float = 0.20
    compte_client: float = 100
    compte_boutique: float = 0

    # 2. Phrase avec les variables
    presentation(nom_boutique, quantite_stock, produit, prix_unitaire, tva, compte_client, compte_boutique)
    
    print("--------------------")

    # 3. Opérations arithmétiques
    ht_unitaire: float = prix_unitaire
    tva_unitaire: float = prix_unitaire * tva
    ttc_unitaire: float = prix_unitaire + tva_unitaire

    print(f"Prix HT : {ht_unitaire:.2f} € ; Prix TTC : {ttc_unitaire:.2f} €")

    print("--------------------")

    # 4. Demander à l’utilisateur combien de chaussettes il veut acheter
    quantite_achat_str: str = input("Combien de paires de chaussettes souhaitez-vous acheter ? ")

    # 5. Conversion en int et vérification que la valeur soit positive et <= stock, sinon fin du programme
    quantite_achat: int = int(quantite_achat_str)
    if(quantite_achat <= 0) :
      print("Veuillez saisir une valeur positive.")
      print("----- Fin du programme -----")
      exit
    elif(quantite_achat > quantite_stock) :
      print("La boutique ne possède pas assez de stock.")
      print("----- Fin du programme -----")
      exit

    # 6. Calculer les montants, le stock restant et débiter les comptes
    montant_ht: float = ht_unitaire * quantite_achat
    montant_tva: float = tva_unitaire * quantite_achat
    montant_ttc: float = ttc_unitaire * quantite_achat
    quantite_stock: int = quantite_stock - quantite_achat
    compte_client: float = compte_client - montant_ttc
    compte_boutique: float = compte_boutique + montant_ttc

    print("Transaction faite :")

    print(f"Montant HT : {montant_ht:.2f} €")
    print(f"TVA : {montant_tva:.2f} €")
    print(f"Montant TTC : {montant_ttc:.2f} €")

    print(f"Compte client : {compte_client:.2f} €")
    print(f"Compte boutique : {compte_boutique:.2f} €")

    print("--------------------")

    # 7. Vérifier les stocks
    if(quantite_stock < 10) :
      print("!! Stock bientôt épuisé !!")
      print("--------------------")

    
    # 8. Ajouter une condition aux stocks
    elif(quantite_stock < 15 and quantite_stock > 10 and montant_ht > 5) :
      print("!! Attention produit presque en ruptures !!")
      print("--------------------")
      
    # 9. Conversion TTC en string et ajout du symbole €
    montant_ttc_str = f"{montant_ttc:.2f} €"

    print("Impression du ticket...")

    print("------------------------------------------------------------")
    print(nom_boutique)
    print("------------------------------------------------------------")
    print(f"{'Produit':<45}{'qté':>5}{'ht':>10}")
    print(f"{produit} ............................. {quantite_achat:>8}{ht_unitaire:>10.2f}")
    print(f"{'Total HT :':>50}{montant_ht:>10.2f}")
    print(f"{'TVA :':>50}{montant_tva:>10.2f}")
    print(f"{'Total TTC :':>50}{montant_ttc:>10.2f}")
    print("------------------------------------------------------------")

    # 11. Afficher le type de toutes les variables
    print("Variables et leurs types")
    print("-----")

    print(f"nom_boutique ({nom_boutique}) = {type(nom_boutique)}")
    print(f"produit ({produit}) = {type(produit)}")

    print("-----")

    print(f"prix_unitaire ({prix_unitaire:.2f}) = {type(prix_unitaire)}")
    print(f"quantite_stock ({quantite_stock}) = {type(quantite_stock)}")
    print(f"tva ({tva:.2f}) = {type(tva)}")
    print(f"compte_client ({compte_client:.2f}) = {type(compte_client)}")
    print(f"compte_boutique ({compte_boutique:.2f}) = {type(compte_boutique)}")

    print("-----")

    print(f"ht_unitaire ({ht_unitaire:.2f}) = {type(ht_unitaire)}")
    print(f"tva_unitaire ({tva_unitaire:.2f}) = {type(tva_unitaire)}")
    print(f"ttc_unitaire ({ttc_unitaire:.2f}) = {type(ttc_unitaire)}")

    print("-----")

    print(f"quantite_achat_str ({quantite_achat_str}) = {type(quantite_achat_str)}")
    print(f"quantite_achat ({quantite_achat}) = {type(quantite_achat)}")

    print("-----")

    print(f"montant_ht ({montant_ht:.2f}) = {type(montant_ht)}")
    print(f"montant_tva ({montant_tva:.2f}) = {type(montant_tva)}")
    print(f"montant_ttc ({montant_ttc:.2f}) = {type(montant_ttc)}")
    print(f"montant_ttc_str ({montant_ttc_str}) = {type(montant_ttc_str)}")

    print("--------------------")
    print(f"{'Fin du programme' :>18}")
    print("--------------------")
    
if __name__ == "__main__":
  main()