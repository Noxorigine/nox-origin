# NØX : analyse des motifs des tirages EuroMillions

Mise à jour : 2026-12-19 06:48 UTC. 2003 tirages (2004-02-13 au 2026-12-18); étoiles : 1063 tirages depuis le 2016-09-27 (12 étoiles).

**Ce n'est pas une prédiction.** Chaque tirage est indépendant du précédent : aucun numéro n'est « dû », aucune combinaison n'est « favorite ». Cette page mesure seulement si l'historique s'écarte de ce que des tirages équitables produisent.

## Verdict : conforme au hasard : rien d'anormal, tous les écarts restent ceux que des tirages équitables produisent

Le plus petit écart vient du test « somme des numéros selon : année bissextile ou non » (p = 0,005) ; corrigé du fait qu'on fait 17 tests à la fois : p = 0,087. Sous le seuil de 5 %, on parle d'écart ; sinon, c'est le hasard ordinaire.

Contrôle : sur 150 séries de tirages purement aléatoires de même taille, 17 montrent un écart au moins aussi marqué que le plus gros écart observé ici (le test « somme des numéros selon : année bissextile ou non », p = 0,005).

## 1. Combien de fois chaque numéro est sorti

Attendu : 200,3 fois par numéro (10 % des tirages). Test d'ensemble (khi-deux, 49 degrés de liberté) : p = 0,132. Numéro le plus extrême, corrigé des 50 numéros : p = 0,126.

| numéro | sorti | fréquence | écart (z) | absent depuis |
|---|---|---|---|---|
| 1 | 187 | 9,34 % | -0,99 | 23 tirages |
| 2 | 187 | 9,34 % | -0,99 | 4 tirages |
| 3 | 196 | 9,79 % | -0,32 | 7 tirages |
| 4 | 201 | 10,03 % | +0,05 | 18 tirages |
| 5 | 205 | 10,23 % | +0,35 | 7 tirages |
| 6 | 193 | 9,64 % | -0,54 | 45 tirages |
| 7 | 206 | 10,28 % | +0,42 | 13 tirages |
| 8 | 193 | 9,64 % | -0,54 | 17 tirages |
| 9 | 187 | 9,34 % | -0,99 | 12 tirages |
| 10 | 221 | 11,03 % | +1,54 | 4 tirages |
| 11 | 196 | 9,79 % | -0,32 | 1 tirages |
| 12 | 202 | 10,08 % | +0,13 | 6 tirages |
| 13 | 205 | 10,23 % | +0,35 | 8 tirages |
| 14 | 208 | 10,38 % | +0,57 | 5 tirages |
| 15 | 205 | 10,23 % | +0,35 | 5 tirages |
| 16 | 199 | 9,94 % | -0,10 | 4 tirages |
| 17 | 221 | 11,03 % | +1,54 | 5 tirages |
| 18 | 178 | 8,89 % | -1,66 | 16 tirages |
| 19 | 221 | 11,03 % | +1,54 | 1 tirages |
| 20 | 204 | 10,18 % | +0,28 | 15 tirages |
| 21 | 215 | 10,73 % | +1,09 | 10 tirages |
| 22 | 160 | 7,99 % | -3,00 | 2 tirages |
| 23 | 226 | 11,28 % | +1,91 | 5 tirages |
| 24 | 204 | 10,18 % | +0,28 | 3 tirages |
| 25 | 211 | 10,53 % | +0,80 | 1 tirages |
| 26 | 208 | 10,38 % | +0,57 | 3 tirages |
| 27 | 206 | 10,28 % | +0,42 | 25 tirages |
| 28 | 192 | 9,59 % | -0,62 | 22 tirages |
| 29 | 219 | 10,93 % | +1,39 | 31 tirages |
| 30 | 200 | 9,99 % | -0,02 | 10 tirages |
| 31 | 189 | 9,44 % | -0,84 | 15 tirages |
| 32 | 182 | 9,09 % | -1,36 | 2 tirages |
| 33 | 175 | 8,74 % | -1,88 | 11 tirages |
| 34 | 201 | 10,03 % | +0,05 | 0 tirages |
| 35 | 211 | 10,53 % | +0,80 | 11 tirages |
| 36 | 188 | 9,39 % | -0,92 | 0 tirages |
| 37 | 216 | 10,78 % | +1,17 | 2 tirages |
| 38 | 204 | 10,18 % | +0,28 | 6 tirages |
| 39 | 200 | 9,99 % | -0,02 | 2 tirages |
| 40 | 180 | 8,99 % | -1,51 | 30 tirages |
| 41 | 182 | 9,09 % | -1,36 | 16 tirages |
| 42 | 226 | 11,28 % | +1,91 | 0 tirages |
| 43 | 182 | 9,09 % | -1,36 | 1 tirages |
| 44 | 231 | 11,53 % | +2,29 | 0 tirages |
| 45 | 210 | 10,48 % | +0,72 | 15 tirages |
| 46 | 177 | 8,84 % | -1,74 | 25 tirages |
| 47 | 189 | 9,44 % | -0,84 | 11 tirages |
| 48 | 200 | 9,99 % | -0,02 | 0 tirages |
| 49 | 201 | 10,03 % | +0,05 | 7 tirages |
| 50 | 215 | 10,73 % | +1,09 | 1 tirages |

## 2. Les numéros « en retard » ont-ils plus de chances de sortir ?

On regarde, pour chaque numéro et chaque tirage, depuis combien de tirages il n'était pas sorti, puis s'il sort. Si un retard augmentait la chance, le taux monterait avec l'absence. Taux équitable : 10 %.

| absent depuis (tirages) | cas observés | sorti | taux | écart (z) |
|---|---|---|---|---|
| 0 (sorti au tirage précédent) | 10010 | 989 | 9,9 % | -0,42 |
| 1 à 4 | 31018 | 3052 | 9,8 % | -1,13 |
| 5 à 9 | 24243 | 2475 | 10,2 % | +1,24 |
| 10 à 14 | 14175 | 1432 | 10,1 % | +0,44 |
| 15 à 19 | 8260 | 865 | 10,5 % | +1,49 |
| 20 tirages et plus | 11883 | 1152 | 9,7 % | -1,18 |

Test d'ensemble : p = 0,341. Les plus longues absences en ce moment : 6 (45 tirages), 29 (31 tirages), 40 (30 tirages), 46 (25 tirages), 27 (25 tirages), 1 (23 tirages). Leur chance au prochain tirage reste de 10 %, comme les autres.

## 3. Les numéros qui sortent ensemble (paires et triplets)

**Les paires** : 1225 paires possibles, chacun attendu 16,35 fois en 2003 tirages. Le plus fréquent est sorti 29 fois. Avec autant de paires possibles, on s'attend à ce que 3,5 paire(s) atteigne(nt) au moins ce score par pur hasard (p = 0,969).

| paire | sorti |
|---|---|
| 4 23 | 29 |
| 23 37 | 29 |
| 39 44 | 29 |
| 1 48 | 28 |
| 10 45 | 28 |
| 15 28 | 28 |

**Les triplets** : 19600 triplets possibles, chacun attendu 1,02 fois en 2003 tirages. Le plus fréquent est sorti 6 fois. Avec autant de triplets possibles, on s'attend à ce que 13,0 triplet(s) atteigne(nt) au moins ce score par pur hasard (p = 1,000).

| triplet | sorti |
|---|---|
| 3 13 42 | 6 |
| 6 24 50 | 6 |
| 10 19 23 | 6 |
| 13 17 21 | 6 |
| 16 26 35 | 6 |
| 19 25 44 | 6 |

Ton exemple **44 47 49** : sorti 1 fois ensemble, attendu 1,0 (derniers : 2021-08-13).

## 4. Forme des tirages

Au moins deux numéros qui se suivent (comme 23 24) : 695 tirages sur 2003 (34,7 %), attendu 35,3 % (p = 0,570).

Nombre de numéros impairs parmi les 5 (p = 0,302) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 46 | 50 |
| 1 | 298 | 299 |
| 2 | 614 | 652 |
| 3 | 698 | 652 |
| 4 | 294 | 299 |
| 5 | 53 | 50 |

Nombre de numéros de 1 à 25 parmi les 5 (p = 0,735) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 43 | 50 |
| 1 | 288 | 299 |
| 2 | 658 | 652 |
| 3 | 676 | 652 |
| 4 | 291 | 299 |
| 5 | 47 | 50 |

## 5. Calendrier : la somme des 5 numéros

Somme moyenne attendue : 127,5. On compare selon le jour, la parité de l'année, les années bissextiles, le mois et l'année. La météo n'est pas testée : je n'ai pas de données météo fiables par jour de tirage.

**jour de la semaine** (p = 0,982) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| mardi | 813 | 127,5 | -0,01 |
| vendredi | 1190 | 127,7 | +0,19 |

**année paire ou impaire** (p = 0,132) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| année paire | 1030 | 126,3 | -1,30 |
| année impaire | 973 | 129,0 | +1,54 |

**année bissextile ou non** (p = 0,005) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| non bissextile | 1486 | 128,9 | +1,76 |
| bissextile | 517 | 123,8 | -2,71 |

**mois** (p = 0,806) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| janvier | 164 | 127,1 | -0,17 |
| février | 152 | 130,8 | +1,31 |
| mars | 167 | 125,4 | -0,87 |
| avril | 164 | 131,1 | +1,50 |
| mai | 172 | 126,4 | -0,49 |
| juin | 166 | 127,4 | -0,06 |
| juillet | 174 | 126,2 | -0,54 |
| août | 171 | 130,3 | +1,20 |
| septembre | 168 | 125,9 | -0,68 |
| octobre | 173 | 128,0 | +0,21 |
| novembre | 161 | 125,9 | -0,66 |
| décembre | 171 | 127,0 | -0,21 |

**année** (p = 0,659) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| 2004 | 47 | 120,7 | -1,50 |
| 2005 | 52 | 126,6 | -0,22 |
| 2006 | 52 | 123,3 | -0,97 |
| 2007 | 52 | 128,2 | +0,16 |
| 2008 | 52 | 123,2 | -1,01 |
| 2009 | 52 | 128,8 | +0,31 |
| 2010 | 53 | 131,7 | +0,98 |
| 2011 | 86 | 128,3 | +0,23 |
| 2012 | 104 | 125,4 | -0,68 |
| 2013 | 105 | 127,6 | +0,03 |
| 2014 | 104 | 129,2 | +0,57 |
| 2015 | 104 | 128,1 | +0,20 |
| 2016 | 105 | 124,4 | -1,04 |
| 2017 | 104 | 126,9 | -0,20 |
| 2018 | 104 | 128,2 | +0,25 |
| 2019 | 105 | 127,8 | +0,08 |
| 2020 | 104 | 122,1 | -1,77 |
| 2021 | 105 | 128,8 | +0,43 |
| 2022 | 104 | 130,2 | +0,90 |
| 2023 | 104 | 132,0 | +1,49 |
| 2024 | 105 | 125,0 | -0,83 |
| 2025 | 104 | 134,4 | +2,28 |
| 2026 | 96 | 128,2 | +0,23 |

## 6. Étoiles (12 étoiles, depuis le 2016-09-27)

Attendu : 177,2 fois par étoile. Test d'ensemble : p = 0,138. Étoile la plus extrême : p = 0,192. Retards : p = 0,887. Paires d'étoiles : p = 0,040.

| étoile | sortie | fréquence | écart (z) |
|---|---|---|---|
| 1 | 157 | 14,8 % | -1,66 |
| 2 | 206 | 19,4 % | +2,37 |
| 3 | 199 | 18,7 % | +1,80 |
| 4 | 160 | 15,1 % | -1,41 |
| 5 | 167 | 15,7 % | -0,84 |
| 6 | 191 | 18,0 % | +1,14 |
| 7 | 167 | 15,7 % | -0,84 |
| 8 | 179 | 16,8 % | +0,15 |
| 9 | 178 | 16,7 % | +0,07 |
| 10 | 169 | 15,9 % | -0,67 |
| 11 | 169 | 15,9 % | -0,67 |
| 12 | 184 | 17,3 % | +0,56 |

## Tous les tests

| test | p |
|---|---|
| fréquence des numéros (ensemble) | 0,132 |
| numéro le plus extrême | 0,126 |
| retards des numéros | 0,341 |
| paires de numéros | 0,969 |
| triplets de numéros | 1,000 |
| parité des numéros | 0,302 |
| bas / haut des numéros | 0,735 |
| numéros consécutifs | 0,570 |
| fréquence des étoiles (ensemble) | 0,138 |
| étoile la plus extrême | 0,192 |
| retards des étoiles | 0,887 |
| paires d'étoiles | 0,040 |
| somme des numéros selon : jour de la semaine | 0,982 |
| somme des numéros selon : année paire ou impaire | 0,132 |
| somme des numéros selon : année bissextile ou non | 0,005 |
| somme des numéros selon : mois | 0,806 |
| somme des numéros selon : année | 0,659 |

Lecture : p est la probabilité d'observer un écart au moins aussi grand si les tirages sont équitables. Un p proche de 0,5 est banal ; sur 15 tests, trouver un p de 0,05 quelque part est normal.
