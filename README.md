# Chiffrement par automates

Ce projet, réalisé dans le cadre d'un **TIPE** (Travaux d'Initiative Personnelle Encadrés), explore l'utilisation des **automates cellulaires** pour la génération et le chiffrement de mots de passe (hachage). 

L'objectif est d'utiliser les propriétés dynamiques et chaotiques des automates pour transformer une chaîne de caractères en une empreinte numérique complexe et difficilement prévisible.

## 🚀 Fonctionnement

L'algorithme repose sur une composition d'automates cellulaires 1D et 2D :
1. **Encodage** : Le texte clair est converti en une grille d'états (base `n` correspondant au nombre de couleurs, pour la visualisation).
2. **Évolution** : La grille subit plusieurs itérations selon des règles de voisinage prédéfinies.
3. **Visualisation** : Le projet utilise `matplotlib` pour représenter graphiquement l'état de l'automate à chaque étape de chiffrement.
