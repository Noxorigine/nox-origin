# NØX : analyse des motifs des tirages EuroMillions

Mise à jour : 2026-12-16 06:13 UTC. 2002 tirages (2004-02-13 au 2026-12-15); étoiles : 1062 tirages depuis le 2016-09-27 (12 étoiles).

**Ce n'est pas une prédiction.** Chaque tirage est indépendant du précédent : aucun numéro n'est « dû », aucune combinaison n'est « favorite ». Cette page mesure seulement si l'historique s'écarte de ce que des tirages équitables produisent.

## Verdict : conforme au hasard : rien d'anormal, tous les écarts restent ceux que des tirages équitables produisent

Le plus petit écart vient du test « somme des numéros selon : année bissextile ou non » (p = 0,006) ; corrigé du fait qu'on fait 17 tests à la fois : p = 0,097. Sous le seuil de 5 %, on parle d'écart ; sinon, c'est le hasard ordinaire.

Contrôle : sur 150 séries de tirages purement aléatoires de même taille, 8 montrent un écart au moins aussi marqué que le plus gros écart observé ici (le test « somme des numéros selon : année bissextile ou non », p = 0,006).

## 1. Combien de fois chaque numéro est sorti

Attendu : 200,2 fois par numéro (10 % des tirages). Test d'ensemble (khi-deux, 49 degrés de liberté) : p = 0,140. Numéro le plus extrême, corrigé des 50 numéros : p = 0,128.

| numéro | sorti | fréquence | écart (z) | absent depuis |
|---|---|---|---|---|
| 1 | 187 | 9,34 % | -0,98 | 22 tirages |
| 2 | 187 | 9,34 % | -0,98 | 3 tirages |
| 3 | 196 | 9,79 % | -0,31 | 6 tirages |
| 4 | 201 | 10,04 % | +0,06 | 17 tirages |
| 5 | 205 | 10,24 % | +0,36 | 6 tirages |
| 6 | 193 | 9,64 % | -0,54 | 44 tirages |
| 7 | 206 | 10,29 % | +0,43 | 12 tirages |
| 8 | 193 | 9,64 % | -0,54 | 16 tirages |
| 9 | 187 | 9,34 % | -0,98 | 11 tirages |
| 10 | 221 | 11,04 % | +1,55 | 3 tirages |
| 11 | 196 | 9,79 % | -0,31 | 0 tirages |
| 12 | 202 | 10,09 % | +0,13 | 5 tirages |
| 13 | 205 | 10,24 % | +0,36 | 7 tirages |
| 14 | 208 | 10,39 % | +0,58 | 4 tirages |
| 15 | 205 | 10,24 % | +0,36 | 4 tirages |
| 16 | 199 | 9,94 % | -0,09 | 3 tirages |
| 17 | 221 | 11,04 % | +1,55 | 4 tirages |
| 18 | 178 | 8,89 % | -1,65 | 15 tirages |
| 19 | 221 | 11,04 % | +1,55 | 0 tirages |
| 20 | 204 | 10,19 % | +0,28 | 14 tirages |
| 21 | 215 | 10,74 % | +1,10 | 9 tirages |
| 22 | 160 | 7,99 % | -2,99 | 1 tirages |
| 23 | 226 | 11,29 % | +1,92 | 4 tirages |
| 24 | 204 | 10,19 % | +0,28 | 2 tirages |
| 25 | 211 | 10,54 % | +0,80 | 0 tirages |
| 26 | 208 | 10,39 % | +0,58 | 2 tirages |
| 27 | 206 | 10,29 % | +0,43 | 24 tirages |
| 28 | 192 | 9,59 % | -0,61 | 21 tirages |
| 29 | 219 | 10,94 % | +1,40 | 30 tirages |
| 30 | 200 | 9,99 % | -0,01 | 9 tirages |
| 31 | 189 | 9,44 % | -0,83 | 14 tirages |
| 32 | 182 | 9,09 % | -1,36 | 1 tirages |
| 33 | 175 | 8,74 % | -1,88 | 10 tirages |
| 34 | 200 | 9,99 % | -0,01 | 5 tirages |
| 35 | 211 | 10,54 % | +0,80 | 10 tirages |
| 36 | 187 | 9,34 % | -0,98 | 2 tirages |
| 37 | 216 | 10,79 % | +1,18 | 1 tirages |
| 38 | 204 | 10,19 % | +0,28 | 5 tirages |
| 39 | 200 | 9,99 % | -0,01 | 1 tirages |
| 40 | 180 | 8,99 % | -1,50 | 29 tirages |
| 41 | 182 | 9,09 % | -1,36 | 15 tirages |
| 42 | 225 | 11,24 % | +1,85 | 9 tirages |
| 43 | 182 | 9,09 % | -1,36 | 0 tirages |
| 44 | 230 | 11,49 % | +2,22 | 6 tirages |
| 45 | 210 | 10,49 % | +0,73 | 14 tirages |
| 46 | 177 | 8,84 % | -1,73 | 24 tirages |
| 47 | 189 | 9,44 % | -0,83 | 10 tirages |
| 48 | 199 | 9,94 % | -0,09 | 7 tirages |
| 49 | 201 | 10,04 % | +0,06 | 6 tirages |
| 50 | 215 | 10,74 % | +1,10 | 0 tirages |

## 2. Les numéros « en retard » ont-ils plus de chances de sortir ?

On regarde, pour chaque numéro et chaque tirage, depuis combien de tirages il n'était pas sorti, puis s'il sort. Si un retard augmentait la chance, le taux monterait avec l'absence. Taux équitable : 10 %.

| absent depuis (tirages) | cas observés | sorti | taux | écart (z) |
|---|---|---|---|---|
| 0 (sorti au tirage précédent) | 10005 | 989 | 9,9 % | -0,40 |
| 1 à 4 | 31004 | 3051 | 9,8 % | -1,12 |
| 5 à 9 | 24231 | 2471 | 10,2 % | +1,17 |
| 10 à 14 | 14167 | 1432 | 10,1 % | +0,46 |
| 15 à 19 | 8256 | 865 | 10,5 % | +1,51 |
| 20 tirages et plus | 11876 | 1152 | 9,7 % | -1,16 |

Test d'ensemble : p = 0,359. Les plus longues absences en ce moment : 6 (44 tirages), 29 (30 tirages), 40 (29 tirages), 46 (24 tirages), 27 (24 tirages), 1 (22 tirages). Leur chance au prochain tirage reste de 10 %, comme les autres.

## 3. Les numéros qui sortent ensemble (paires et triplets)

**Les paires** : 1225 paires possibles, chacun attendu 16,34 fois en 2002 tirages. Le plus fréquent est sorti 29 fois. Avec autant de paires possibles, on s'attend à ce que 3,5 paire(s) atteigne(nt) au moins ce score par pur hasard (p = 0,968).

| paire | sorti |
|---|---|
| 4 23 | 29 |
| 23 37 | 29 |
| 39 44 | 29 |
| 1 48 | 28 |
| 10 45 | 28 |
| 15 28 | 28 |

**Les triplets** : 19600 triplets possibles, chacun attendu 1,02 fois en 2002 tirages. Le plus fréquent est sorti 6 fois. Avec autant de triplets possibles, on s'attend à ce que 12,9 triplet(s) atteigne(nt) au moins ce score par pur hasard (p = 1,000).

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

Au moins deux numéros qui se suivent (comme 23 24) : 695 tirages sur 2002 (34,7 %), attendu 35,3 % (p = 0,582).

Nombre de numéros impairs parmi les 5 (p = 0,284) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 45 | 50 |
| 1 | 298 | 299 |
| 2 | 614 | 652 |
| 3 | 698 | 652 |
| 4 | 294 | 299 |
| 5 | 53 | 50 |

Nombre de numéros de 1 à 25 parmi les 5 (p = 0,687) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 42 | 50 |
| 1 | 288 | 299 |
| 2 | 658 | 652 |
| 3 | 676 | 652 |
| 4 | 291 | 299 |
| 5 | 47 | 50 |

## 5. Calendrier : la somme des 5 numéros

Somme moyenne attendue : 127,5. On compare selon le jour, la parité de l'année, les années bissextiles, le mois et l'année. La météo n'est pas testée : je n'ai pas de données météo fiables par jour de tirage.

**jour de la semaine** (p = 0,993) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| mardi | 813 | 127,5 | -0,01 |
| vendredi | 1189 | 127,6 | +0,12 |

**année paire ou impaire** (p = 0,119) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| année paire | 1029 | 126,2 | -1,37 |
| année impaire | 973 | 129,0 | +1,54 |

**année bissextile ou non** (p = 0,006) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| non bissextile | 1485 | 128,9 | +1,70 |
| bissextile | 517 | 123,8 | -2,71 |

**mois** (p = 0,797) :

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
| décembre | 170 | 126,5 | -0,40 |

**année** (p = 0,663) :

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
| 2026 | 95 | 127,4 | -0,02 |

## 6. Étoiles (12 étoiles, depuis le 2016-09-27)

Attendu : 177,0 fois par étoile. Test d'ensemble : p = 0,157. Étoile la plus extrême : p = 0,226. Retards : p = 0,906. Paires d'étoiles : p = 0,043.

| étoile | sortie | fréquence | écart (z) |
|---|---|---|---|
| 1 | 157 | 14,8 % | -1,65 |
| 2 | 205 | 19,3 % | +2,31 |
| 3 | 199 | 18,7 % | +1,81 |
| 4 | 160 | 15,1 % | -1,40 |
| 5 | 167 | 15,7 % | -0,82 |
| 6 | 190 | 17,9 % | +1,07 |
| 7 | 167 | 15,7 % | -0,82 |
| 8 | 179 | 16,9 % | +0,16 |
| 9 | 178 | 16,8 % | +0,08 |
| 10 | 169 | 15,9 % | -0,66 |
| 11 | 169 | 15,9 % | -0,66 |
| 12 | 184 | 17,3 % | +0,58 |

## Tous les tests

| test | p |
|---|---|
| fréquence des numéros (ensemble) | 0,140 |
| numéro le plus extrême | 0,128 |
| retards des numéros | 0,359 |
| paires de numéros | 0,968 |
| triplets de numéros | 1,000 |
| parité des numéros | 0,284 |
| bas / haut des numéros | 0,687 |
| numéros consécutifs | 0,582 |
| fréquence des étoiles (ensemble) | 0,157 |
| étoile la plus extrême | 0,226 |
| retards des étoiles | 0,906 |
| paires d'étoiles | 0,043 |
| somme des numéros selon : jour de la semaine | 0,993 |
| somme des numéros selon : année paire ou impaire | 0,119 |
| somme des numéros selon : année bissextile ou non | 0,006 |
| somme des numéros selon : mois | 0,797 |
| somme des numéros selon : année | 0,663 |

Lecture : p est la probabilité d'observer un écart au moins aussi grand si les tirages sont équitables. Un p proche de 0,5 est banal ; sur 15 tests, trouver un p de 0,05 quelque part est normal.
