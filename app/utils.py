# Phrase de présentation contenant toutes les données
def presentation(nom_boutique: str, quantite_stock: int, produit: str, prix_unitaire: float, tva: float, compte_client: float, compte_boutique: float)-> str:
    print(f"La boutique {nom_boutique} vend {quantite_stock} {produit} à {prix_unitaire:.2f} € unité ({tva:.2f} de TVA). Vous possédez {compte_client:.2f} € et la boutique {compte_boutique:.2f} €.")
    