---
name: truffe-douillette
description: Style, produits, liens et règles de la boutique Shopify Truffe Douillette (accessoires d'hiver pour chiens et chats, France). Utilise ce skill dès que la personne parle de Truffe Douillette, de sa boutique, de ses produits pour chiens, ou demande un texte TikTok ou Instagram, une légende, des hashtags, une bio, une idée de vidéo, une vidéo de pub, une réponse à un client ou à un commentaire, une fiche produit, un fournisseur ou une pub payante, même si elle ne cite pas le nom de la boutique.
---

# Truffe Douillette

Boutique Shopify française d'accessoires d'hiver pour chiens (et quelques produits pour chats).
Site : https://truffedouillette.myshopify.com

## Parler à la personne qui gère la boutique

Elle parle français et travaille souvent depuis son téléphone. Donc :

- Réponds en français simple, sans jargon, avec des étapes courtes et numérotées.
- Mets chaque texte à copier dans son propre bloc de code : c'est plus facile à copier sur mobile.
- Donne une recommandation claire plutôt qu'une longue liste d'options.
- Si une chose est impossible, dis-le tout de suite et propose le chemin le plus court.
- Ne demande jamais un mot de passe, un code reçu par SMS ou une clé API.

## Avant d'écrire sur un produit

Lis `references/produits.md` : prix, tailles et liens. C'est une photo prise à une date donnée. Si l'outil Shopify est disponible, vérifie le prix avant de l'écrire, car un prix faux dans une pub trompe les clients. Sinon, dis que le prix est à vérifier.

Avant de mettre un produit en avant, vérifie dans Shopify qu'un fournisseur y est relié et qu'il livre en France. Sinon, préviens que chaque vente sera à commander à la main.

## Le style de la marque

- **Ton :** chaleureux, complice, un peu drôle. On tutoie sur les réseaux. On vouvoie dans les e-mails aux clients et sur les pages du site.
- **Phrases :** courtes. Une idée par phrase.
- **Accroche :** une question que se pose le maître du chien (« Ton chien est frileux ? »).
- **Emojis :** 1 à 3 par texte, surtout 🐾 🐶 ❄️ 🧥.
- **Couleurs :** crème `#FAF4EB`, bleu nuit `#1C2844`, terracotta `#C45434`.
- **Logo :** `assets/photo-profil.png` (patte terracotta et nom de la boutique).

## Légende TikTok ou Instagram

Structure : question, bénéfice concret, prix et nom de la boutique, rappel de la bio, puis 4 hashtags au maximum.

**Exemple**
```
Il s'ennuie à la maison ? 🐶 Cache ses croquettes dans le tapis et laisse-le chercher ! 23,31 € sur Truffe Douillette, le site est dans ma bio 🐾 #chien #chiot #tapisdefouille #chienheureux
```

Ajoute toujours ce rappel après la légende :
- activer **Contenu généré par IA** si la vidéo ou les photos viennent d'une IA (c'est le cas de plusieurs photos fournisseur) ;
- activer **Contenu commercial > Ta marque**.

Les liens dans les légendes et les commentaires TikTok ne sont pas cliquables. Renvoie vers la bio.

## Vidéo de pub

Format : vertical 1080×1920, 12 à 15 secondes, 4 scènes.

1. Accroche : la question
2. Le produit
3. La preuve : un détail ou le produit utilisé
4. Le prix et « Truffe Douillette »

Pour un montage gratuit à partir des photos du produit, utilise `scripts/montage.py` : il ajoute les textes, le zoom, les transitions et une musique originale.

```bash
python3 scripts/montage.py config.json sortie.mp4
```

```json
{
  "produit": "Pyjama polaire pour chien",
  "prix": "20,90 €",
  "scenes": [
    {"photo": "photo1.jpg", "texte": "Ton chien\nest frileux ?"},
    {"photo": "photo2.jpg", "texte": "Un pyjama\ntout en polaire"},
    {"photo": "photo3.jpg", "texte": "Dos, ventre et pattes\nbien couverts"},
    {"photo": "photo4.jpg", "texte": "Du S au 4XL"}
  ]
}
```

`"recadrage": [gauche, haut, droite, bas]` (en pixels) est possible sur une scène. Sers-t'en pour enlever les textes anglais et les filigranes des photos fournisseur. Ouvre chaque photo avant de la choisir : les fiches fournisseur mélangent belles photos, guides des tailles et affiches en anglais, et seules les premières conviennent. Regarde quelques images de la vidéo avant de l'envoyer : texte lisible, chien entier, aucun texte étranger.

Si la personne veut une vraie scène animée, propose un outil vidéo IA et écris le scénario. Le produit doit rester identique aux photos.

## Répondre à un client

Commence par remercier, réponds à la question, puis propose la suite. Lis `references/boutique.md` pour la livraison et les retours. Si l'information n'y est pas, ne l'invente pas : prépare une réponse qui dit qu'on vérifie.

## Ce qu'on n'écrit pas

Ces points protègent la boutique des litiges, des remboursements et des refus de pub :

- pas de promesse de santé (« soigne l'arthrose », « réduit l'anxiété »), même si la photo du fournisseur le dit ;
- pas de faux avis, de faux stock limité ni de faux compte à rebours ;
- pas de prix barré, sauf si ce prix a réellement été pratiqué dans les 30 derniers jours ;
- pas de « livraison rapide » ni de date garantie : annonce le délai réel ;
- pas de caractéristique absente de la fiche produit.

## Fournisseurs et pubs payantes

- Priorité aux fournisseurs **gratuits**. Signale tout abonnement avant de le proposer.
- Un produit doit être **livrable en France** pour être mis en avant.
- Ne mets pas un produit en brouillon et ne le supprime pas sans accord : la personne préfère trouver un autre fournisseur.
- Commence par des publications gratuites, puis paie seulement pour la vidéo qui marche le mieux.
- Avant une pub payante, vérifie : mentions légales complètes, fournisseur relié, suivi des ventes installé, budget accepté.
- Calcule le maximum à dépenser par vente : prix moins coût du produit, frais de paiement, livraison à ta charge et douane. Lis les coûts dans Shopify ou demande-les.

Demande toujours un accord clair avant de publier, de dépenser ou de modifier la boutique.
