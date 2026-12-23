# NØX : analyse des motifs des tirages EuroMillions

Mise à jour : 2026-12-23 09:05 UTC. 2004 tirages (2004-02-13 au 2026-12-22); étoiles : 1064 tirages depuis le 2016-09-27 (12 étoiles).

**Ce n'est pas une prédiction.** Chaque tirage est indépendant du précédent : aucun numéro n'est « dû », aucune combinaison n'est « favorite ». Cette page mesure seulement si l'historique s'écarte de ce que des tirages équitables produisent.

## Verdict : conforme au hasard : rien d'anormal, tous les écarts restent ceux que des tirages équitables produisent

Le plus petit écart vient du test « somme des numéros selon : année bissextile ou non » (p = 0,006) ; corrigé du fait qu'on fait 17 tests à la fois : p = 0,092. Sous le seuil de 5 %, on parle d'écart ; sinon, c'est le hasard ordinaire.

Contrôle : sur 150 séries de tirages purement aléatoires de même taille, 14 montrent un écart au moins aussi marqué que le plus gros écart observé ici (le test « somme des numéros selon : année bissextile ou non », p = 0,006).

## 1. Combien de fois chaque numéro est sorti

Attendu : 200,4 fois par numéro (10 % des tirages). Test d'ensemble (khi-deux, 49 degrés de liberté) : p = 0,134. Numéro le plus extrême, corrigé des 50 numéros : p = 0,123.

| numéro | sorti | fréquence | écart (z) | absent depuis |
|---|---|---|---|---|
| 1 | 187 | 9,33 % | -1,00 | 24 tirages |
| 2 | 187 | 9,33 % | -1,00 | 5 tirages |
| 3 | 197 | 9,83 % | -0,25 | 0 tirages |
| 4 | 201 | 10,03 % | +0,04 | 19 tirages |
| 5 | 205 | 10,23 % | +0,34 | 8 tirages |
| 6 | 193 | 9,63 % | -0,55 | 46 tirages |
| 7 | 206 | 10,28 % | +0,42 | 14 tirages |
| 8 | 193 | 9,63 % | -0,55 | 18 tirages |
| 9 | 187 | 9,33 % | -1,00 | 13 tirages |
| 10 | 221 | 11,03 % | +1,53 | 5 tirages |
| 11 | 196 | 9,78 % | -0,33 | 2 tirages |
| 12 | 202 | 10,08 % | +0,12 | 7 tirages |
| 13 | 205 | 10,23 % | +0,34 | 9 tirages |
| 14 | 209 | 10,43 % | +0,64 | 0 tirages |
| 15 | 205 | 10,23 % | +0,34 | 6 tirages |
| 16 | 199 | 9,93 % | -0,10 | 5 tirages |
| 17 | 221 | 11,03 % | +1,53 | 6 tirages |
| 18 | 179 | 8,93 % | -1,59 | 0 tirages |
| 19 | 222 | 11,08 % | +1,61 | 0 tirages |
| 20 | 204 | 10,18 % | +0,27 | 16 tirages |
| 21 | 215 | 10,73 % | +1,09 | 11 tirages |
| 22 | 160 | 7,98 % | -3,01 | 3 tirages |
| 23 | 226 | 11,28 % | +1,91 | 6 tirages |
| 24 | 204 | 10,18 % | +0,27 | 4 tirages |
| 25 | 211 | 10,53 % | +0,79 | 2 tirages |
| 26 | 208 | 10,38 % | +0,57 | 4 tirages |
| 27 | 206 | 10,28 % | +0,42 | 26 tirages |
| 28 | 192 | 9,58 % | -0,63 | 23 tirages |
| 29 | 219 | 10,93 % | +1,38 | 32 tirages |
| 30 | 200 | 9,98 % | -0,03 | 11 tirages |
| 31 | 189 | 9,43 % | -0,85 | 16 tirages |
| 32 | 182 | 9,08 % | -1,37 | 3 tirages |
| 33 | 175 | 8,73 % | -1,89 | 12 tirages |
| 34 | 201 | 10,03 % | +0,04 | 1 tirages |
| 35 | 211 | 10,53 % | +0,79 | 12 tirages |
| 36 | 189 | 9,43 % | -0,85 | 0 tirages |
| 37 | 216 | 10,78 % | +1,16 | 3 tirages |
| 38 | 204 | 10,18 % | +0,27 | 7 tirages |
| 39 | 200 | 9,98 % | -0,03 | 3 tirages |
| 40 | 180 | 8,98 % | -1,52 | 31 tirages |
| 41 | 182 | 9,08 % | -1,37 | 17 tirages |
| 42 | 226 | 11,28 % | +1,91 | 1 tirages |
| 43 | 182 | 9,08 % | -1,37 | 2 tirages |
| 44 | 231 | 11,53 % | +2,28 | 1 tirages |
| 45 | 210 | 10,48 % | +0,71 | 16 tirages |
| 46 | 177 | 8,83 % | -1,74 | 26 tirages |
| 47 | 189 | 9,43 % | -0,85 | 12 tirages |
| 48 | 200 | 9,98 % | -0,03 | 1 tirages |
| 49 | 201 | 10,03 % | +0,04 | 8 tirages |
| 50 | 215 | 10,73 % | +1,09 | 2 tirages |

## 2. Les numéros « en retard » ont-ils plus de chances de sortir ?

On regarde, pour chaque numéro et chaque tirage, depuis combien de tirages il n'était pas sorti, puis s'il sort. Si un retard augmentait la chance, le taux monterait avec l'absence. Taux équitable : 10 %.

| absent depuis (tirages) | cas observés | sorti | taux | écart (z) |
|---|---|---|---|---|
| 0 (sorti au tirage précédent) | 10015 | 990 | 9,9 % | -0,40 |
| 1 à 4 | 31032 | 3053 | 9,8 % | -1,13 |
| 5 à 9 | 24253 | 2477 | 10,2 % | +1,26 |
| 10 à 14 | 14182 | 1432 | 10,1 % | +0,42 |
| 15 à 19 | 8267 | 866 | 10,5 % | +1,50 |
| 20 tirages et plus | 11890 | 1152 | 9,7 % | -1,20 |

Test d'ensemble : p = 0,328. Les plus longues absences en ce moment : 6 (46 tirages), 29 (32 tirages), 40 (31 tirages), 46 (26 tirages), 27 (26 tirages), 1 (24 tirages). Leur chance au prochain tirage reste de 10 %, comme les autres.

## 3. Les numéros qui sortent ensemble (paires et triplets)

**Les paires** : 1225 paires possibles, chacun attendu 16,36 fois en 2004 tirages. Le plus fréquent est sorti 29 fois. Avec autant de paires possibles, on s'attend à ce que 3,5 paire(s) atteigne(nt) au moins ce score par pur hasard (p = 0,970).

| paire | sorti |
|---|---|
| 4 23 | 29 |
| 23 37 | 29 |
| 39 44 | 29 |
| 1 48 | 28 |
| 10 45 | 28 |
| 15 28 | 28 |

**Les triplets** : 19600 triplets possibles, chacun attendu 1,02 fois en 2004 tirages. Le plus fréquent est sorti 6 fois. Avec autant de triplets possibles, on s'attend à ce que 13,0 triplet(s) atteigne(nt) au moins ce score par pur hasard (p = 1,000).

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

Au moins deux numéros qui se suivent (comme 23 24) : 696 tirages sur 2004 (34,7 %), attendu 35,3 % (p = 0,591).

Nombre de numéros impairs parmi les 5 (p = 0,314) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 46 | 50 |
| 1 | 298 | 299 |
| 2 | 615 | 653 |
| 3 | 698 | 653 |
| 4 | 294 | 299 |
| 5 | 53 | 50 |

Nombre de numéros de 1 à 25 parmi les 5 (p = 0,743) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 43 | 50 |
| 1 | 288 | 299 |
| 2 | 658 | 653 |
| 3 | 676 | 653 |
| 4 | 292 | 299 |
| 5 | 47 | 50 |

## 5. Calendrier : la somme des 5 numéros

Somme moyenne attendue : 127,5. On compare selon le jour, la parité de l'année, les années bissextiles, le mois et l'année. La météo n'est pas testée : je n'ai pas de données météo fiables par jour de tirage.

**jour de la semaine** (p = 0,981) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| mardi | 814 | 127,4 | -0,05 |
| vendredi | 1190 | 127,7 | +0,19 |

**année paire ou impaire** (p = 0,126) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| année paire | 1031 | 126,2 | -1,33 |
| année impaire | 973 | 129,0 | +1,54 |

**année bissextile ou non** (p = 0,006) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| non bissextile | 1487 | 128,9 | +1,73 |
| bissextile | 517 | 123,8 | -2,71 |

**mois** (p = 0,802) :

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
| décembre | 172 | 126,8 | -0,31 |

**année** (p = 0,662) :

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
| 2026 | 97 | 127,8 | +0,11 |

## 6. Étoiles (12 étoiles, depuis le 2016-09-27)

Attendu : 177,3 fois par étoile. Test d'ensemble : p = 0,139. Étoile la plus extrême : p = 0,199. Retards : p = 0,885. Paires d'étoiles : p = 0,041.

| étoile | sortie | fréquence | écart (z) |
|---|---|---|---|
| 1 | 157 | 14,8 % | -1,67 |
| 2 | 206 | 19,4 % | +2,36 |
| 3 | 199 | 18,7 % | +1,78 |
| 4 | 161 | 15,1 % | -1,34 |
| 5 | 167 | 15,7 % | -0,85 |
| 6 | 192 | 18,0 % | +1,21 |
| 7 | 167 | 15,7 % | -0,85 |
| 8 | 179 | 16,8 % | +0,14 |
| 9 | 178 | 16,7 % | +0,05 |
| 10 | 169 | 15,9 % | -0,69 |
| 11 | 169 | 15,9 % | -0,69 |
| 12 | 184 | 17,3 % | +0,55 |

## Tous les tests

| test | p |
|---|---|
| fréquence des numéros (ensemble) | 0,134 |
| numéro le plus extrême | 0,123 |
| retards des numéros | 0,328 |
| paires de numéros | 0,970 |
| triplets de numéros | 1,000 |
| parité des numéros | 0,314 |
| bas / haut des numéros | 0,743 |
| numéros consécutifs | 0,591 |
| fréquence des étoiles (ensemble) | 0,139 |
| étoile la plus extrême | 0,199 |
| retards des étoiles | 0,885 |
| paires d'étoiles | 0,041 |
| somme des numéros selon : jour de la semaine | 0,981 |
| somme des numéros selon : année paire ou impaire | 0,126 |
| somme des numéros selon : année bissextile ou non | 0,006 |
| somme des numéros selon : mois | 0,802 |
| somme des numéros selon : année | 0,662 |

Lecture : p est la probabilité d'observer un écart au moins aussi grand si les tirages sont équitables. Un p proche de 0,5 est banal ; sur 15 tests, trouver un p de 0,05 quelque part est normal.
