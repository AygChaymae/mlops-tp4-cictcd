
import pandas as pd

df = pd.read_csv("data/reviews_v2.csv")

positive = """
Excellent produit, je suis ravi de mon achat
La qualite est vraiment excellente
Je recommande ce service sans hesitation
Produit solide et tres pratique
Livraison rapide et soignee
Je suis pleinement satisfait
Un produit efficace et de bonne qualite
Le service client est excellent
Tres bonne qualite de fabrication
Achat reussi, je suis content
Produit performant et fiable
Une livraison impeccable
Excellent service apres vente
Je suis agreablement surpris
Le produit est parfait
Tres satisfait du rapport qualite-prix
Service rapide et professionnel
Une experience positive
Produit conforme a la description
La qualite depasse mes attentes
Je recommande vivement cette marque
Le produit fonctionne tres bien
Un service client remarquable
Tres heureux de cet achat
Produit de qualite superieure
Une commande recue rapidement
Le service est efficace et sympathique
Un achat que je recommande
Excellent choix pour ce prix
Produit simple et efficace
La livraison est arrivee a temps
Je suis satisfait de la qualite
Tres belle finition du produit
Un produit durable et performant
Service client reactif et professionnel
Le produit est en parfait etat
Une experience vraiment satisfaisante
Tres bon rapport qualite-prix
Je racheterai ce produit
Produit impeccable et fonctionnel
La commande correspond a mes attentes
Service de livraison excellent
Un achat tres utile
Je suis ravi du service
Produit confortable et pratique
Une excellente surprise
Le produit est facile a utiliser
Tres bonne experience avec ce vendeur
Service fiable et rapide
La qualite du produit est remarquable
Je recommande fortement cet article
Le produit repond parfaitement a mes besoins
Une commande sans aucun probleme
Tres satisfait de cette commande
Un produit que je trouve excellent
Service apres vente efficace
Livraison rapide et emballage soigne
Produit robuste et bien concu
Une prestation de grande qualite
Je suis content du resultat
Produit de bonne fabrication
Une experience client excellente
Le service a ete tres professionnel
Article conforme et fonctionnel
La commande est arrivee en parfait etat
Un produit fiable au quotidien
Tres bonne prestation
Je suis satisfait de mon choix
Produit efficace et facile a installer
Une livraison sans retard
Le vendeur est serieux et sympathique
Excellent article pour son prix
Une qualite vraiment satisfaisante
Je recommande ce vendeur
Un achat dont je suis pleinement satisfait
""".strip().splitlines()

negative = """
Produit de mauvaise qualite
Je suis vraiment decu de mon achat
Service client deplorable
Livraison beaucoup trop lente
Le produit ne fonctionne plus
Une experience tres negative
Produit fragile et mal fabrique
Je regrette cette commande
Le service est vraiment mauvais
Produit casse apres quelques jours
Une qualite tres mediocre
Livraison en retard de plusieurs jours
Je suis totalement insatisfait
Le produit est inutilisable
Service client lent et inefficace
Un achat que je regrette fortement
Produit defectueux des la reception
Tres mauvaise experience avec ce vendeur
Le prix est excessif pour cette qualite
Je deconseille cet article
Le produit est arrive endommage
Service apres vente inexistant
La commande ne correspond pas a mes attentes
Un produit vraiment decevant
La livraison est catastrophique
Produit non conforme a la description
Je ne recommande pas ce vendeur
Une perte de temps et d'argent
Service client irrespectueux
Le produit est tombe en panne rapidement
La qualite est insuffisante
Tres decu du service
Un produit mal concu
Emballage abime et produit casse
Le produit est difficile a utiliser
Service de livraison mediocre
Je suis mecontent du resultat
Une commande incomplete
Le produit presente plusieurs defauts
Une experience client horrible
Produit beaucoup trop cher
Le service ne respecte pas ses engagements
Je regrette mon choix
Produit fragile et peu fiable
Une prestation catastrophique
Le vendeur ne repond pas aux messages
Le produit est arrive en mauvais etat
Tres insatisfait de cette commande
Un service client incompetent
Produit inutilisable apres une semaine
La qualite ne justifie pas le prix
Une livraison vraiment decevante
Le produit est mal assemble
Je ne racheterai pas cet article
Service lent et peu professionnel
Produit abime des la premiere utilisation
Une mauvaise surprise
La commande est arrivee tres tard
Produit defectueux et mal emballe
Je deconseille fortement ce vendeur
Un achat inutile et couteux
Le service apres vente est mauvais
Le produit ne correspond pas aux photos
Une qualite vraiment deplorable
Je suis decu du rapport qualite-prix
Produit peu performant
La livraison a ete tres mal organisee
Un article de fabrication mediocre
Le service est catastrophique
Produit non fonctionnel
Je suis insatisfait de la qualite
Un vendeur peu serieux
Le produit presente un defaut majeur
Une commande que je regrette
Tres mauvaise prestation
""".strip().splitlines()

new_data = pd.DataFrame({
    "text": positive + negative,
    "label": [1] * len(positive) + [0] * len(negative)
})

df = pd.concat([df, new_data], ignore_index=True)
df = df.drop_duplicates(subset=["text"])
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

df.to_csv("data/reviews.csv", index=False)

print("Dataset enrichi avec succes")
print("Nombre total :", len(df))
print(df["label"].value_counts())
