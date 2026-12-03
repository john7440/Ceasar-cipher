# Chiffrement de César

Exercice Python sur le décalage de César. Il utilise uniquement la bibliothèque standard, sans dépendance à installer.

## Chiffrer un message

```bash
python ceasar.py "bonjour" 3
```

Sans argument, le script demande le message et la clé. Avec des arguments, fournir le texte et un entier. Le texte est mis en minuscules ; seules les lettres ASCII de `a` à `z` sont décalées, avec retour à `a` après `z`.

## Rechercher un déchiffrement

```bash
python Ceasar_cipher_decrypt.py "erqmrxu"
```

[Ceasar_cipher_decrypt.py](Ceasar_cipher_decrypt.py) essaie les 26 décalages et propose un candidat à partir de fréquences et de mots français. Sans argument, il utilise les exemples intégrés. Fournir du texte en minuscules : le script de déchiffrement ne normalise pas la casse.

Le classement est une heuristique, souvent imprécise sur les messages courts. Le chiffre de César ne protège pas des données sensibles.
