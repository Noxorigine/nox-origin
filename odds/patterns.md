# NØX : analyse des motifs des tirages EuroMillions

Mise à jour : 2026-12-31 08:04 UTC. 2006 tirages (2004-02-13 au 2026-12-29); étoiles : 1066 tirages depuis le 2016-09-27 (12 étoiles).

**Ce n'est pas une prédiction.** Chaque tirage est indépendant du précédent : aucun numéro n'est « dû », aucune combinaison n'est « favorite ». Cette page mesure seulement si l'historique s'écarte de ce que des tirages équitables produisent.

## Verdict : conforme au hasard : rien d'anormal, tous les écarts restent ceux que des tirages équitables produisent

Le plus petit écart vient du test « somme des numéros selon : année bissextile ou non » (p = 0,005) ; corrigé du fait qu'on fait 17 tests à la fois : p = 0,089. Sous le seuil de 5 %, on parle d'écart ; sinon, c'est le hasard ordinaire.

Contrôle : sur 150 séries de tirages purement aléatoires de même taille, 15 montrent un écart au moins aussi marqué que le plus gros écart observé ici (le test « somme des numéros selon : année bissextile ou non », p = 0,005).

## 1. Combien de fois chaque numéro est sorti

Attendu : 200,6 fois par numéro (10 % des tirages). Test d'ensemble (khi-deux, 49 degrés de liberté) : p = 0,130. Numéro le plus extrême, corrigé des 50 numéros : p = 0,118.

| numéro | sorti | fréquence | écart (z) | absent depuis |
|---|---|---|---|---|
| 1 | 187 | 9,32 % | -1,01 | 26 tirages |
| 2 | 187 | 9,32 % | -1,01 | 7 tirages |
| 3 | 197 | 9,82 % | -0,27 | 2 tirages |
| 4 | 201 | 10,02 % | +0,03 | 21 tirages |
| 5 | 205 | 10,22 % | +0,33 | 10 tirages |
| 6 | 193 | 9,62 % | -0,57 | 48 tirages |
| 7 | 207 | 10,32 % | +0,48 | 1 tirages |
| 8 | 193 | 9,62 % | -0,57 | 20 tirages |
| 9 | 187 | 9,32 % | -1,01 | 15 tirages |
| 10 | 221 | 11,02 % | +1,52 | 7 tirages |
| 11 | 196 | 9,77 % | -0,34 | 4 tirages |
| 12 | 202 | 10,07 % | +0,10 | 9 tirages |
| 13 | 206 | 10,27 % | +0,40 | 0 tirages |
| 14 | 209 | 10,42 % | +0,63 | 2 tirages |
| 15 | 205 | 10,22 % | +0,33 | 8 tirages |
| 16 | 200 | 9,97 % | -0,04 | 1 tirages |
| 17 | 221 | 11,02 % | +1,52 | 8 tirages |
| 18 | 179 | 8,92 % | -1,61 | 2 tirages |
| 19 | 222 | 11,07 % | +1,59 | 2 tirages |
| 20 | 204 | 10,17 % | +0,25 | 18 tirages |
| 21 | 215 | 10,72 % | +1,07 | 13 tirages |
| 22 | 160 | 7,98 % | -3,02 | 5 tirages |
| 23 | 226 | 11,27 % | +1,89 | 8 tirages |
| 24 | 204 | 10,17 % | +0,25 | 6 tirages |
| 25 | 211 | 10,52 % | +0,77 | 4 tirages |
| 26 | 209 | 10,42 % | +0,63 | 0 tirages |
| 27 | 207 | 10,32 % | +0,48 | 1 tirages |
| 28 | 192 | 9,57 % | -0,64 | 25 tirages |
| 29 | 219 | 10,92 % | +1,37 | 34 tirages |
| 30 | 200 | 9,97 % | -0,04 | 13 tirages |
| 31 | 189 | 9,42 % | -0,86 | 18 tirages |
| 32 | 182 | 9,07 % | -1,38 | 5 tirages |
| 33 | 175 | 8,72 % | -1,91 | 14 tirages |
| 34 | 201 | 10,02 % | +0,03 | 3 tirages |
| 35 | 212 | 10,57 % | +0,85 | 0 tirages |
| 36 | 190 | 9,47 % | -0,79 | 0 tirages |
| 37 | 217 | 10,82 % | +1,22 | 0 tirages |
| 38 | 204 | 10,17 % | +0,25 | 9 tirages |
| 39 | 201 | 10,02 % | +0,03 | 1 tirages |
| 40 | 180 | 8,97 % | -1,53 | 33 tirages |
| 41 | 183 | 9,12 % | -1,31 | 1 tirages |
| 42 | 226 | 11,27 % | +1,89 | 3 tirages |
| 43 | 182 | 9,07 % | -1,38 | 4 tirages |
| 44 | 231 | 11,52 % | +2,26 | 3 tirages |
| 45 | 210 | 10,47 % | +0,70 | 18 tirages |
| 46 | 177 | 8,82 % | -1,76 | 28 tirages |
| 47 | 189 | 9,42 % | -0,86 | 14 tirages |
| 48 | 200 | 9,97 % | -0,04 | 3 tirages |
| 49 | 201 | 10,02 % | +0,03 | 10 tirages |
| 50 | 215 | 10,72 % | +1,07 | 4 tirages |

## 2. Les numéros « en retard » ont-ils plus de chances de sortir ?

On regarde, pour chaque numéro et chaque tirage, depuis combien de tirages il n'était pas sorti, puis s'il sort. Si un retard augmentait la chance, le taux monterait avec l'absence. Taux équitable : 10 %.

| absent depuis (tirages) | cas observés | sorti | taux | écart (z) |
|---|---|---|---|---|
| 0 (sorti au tirage précédent) | 10025 | 990 | 9,9 % | -0,43 |
| 1 à 4 | 31062 | 3056 | 9,8 % | -1,13 |
| 5 à 9 | 24275 | 2479 | 10,2 % | +1,26 |
| 10 à 14 | 14196 | 1435 | 10,1 % | +0,46 |
| 15 à 19 | 8277 | 867 | 10,5 % | +1,50 |
| 20 tirages et plus | 11904 | 1153 | 9,7 % | -1,22 |

Test d'ensemble : p = 0,321. Les plus longues absences en ce moment : 6 (48 tirages), 29 (34 tirages), 40 (33 tirages), 46 (28 tirages), 1 (26 tirages), 28 (25 tirages). Leur chance au prochain tirage reste de 10 %, comme les autres.

## 3. Les numéros qui sortent ensemble (paires et triplets)

**Les paires** : 1225 paires possibles, chacun attendu 16,38 fois en 2006 tirages. Le plus fréquent est sorti 29 fois. Avec autant de paires possibles, on s'attend à ce que 3,6 paire(s) atteigne(nt) au moins ce score par pur hasard (p = 0,971).

| paire | sorti |
|---|---|
| 4 23 | 29 |
| 23 37 | 29 |
| 39 44 | 29 |
| 1 48 | 28 |
| 10 45 | 28 |
| 15 28 | 28 |

**Les triplets** : 19600 triplets possibles, chacun attendu 1,02 fois en 2006 tirages. Le plus fréquent est sorti 6 fois. Avec autant de triplets possibles, on s'attend à ce que 13,1 triplet(s) atteigne(nt) au moins ce score par pur hasard (p = 1,000).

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

Au moins deux numéros qui se suivent (comme 23 24) : 697 tirages sur 2006 (34,7 %), attendu 35,3 % (p = 0,601).

Nombre de numéros impairs parmi les 5 (p = 0,304) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 46 | 50 |
| 1 | 298 | 299 |
| 2 | 615 | 653 |
| 3 | 699 | 653 |
| 4 | 295 | 299 |
| 5 | 53 | 50 |

Nombre de numéros de 1 à 25 parmi les 5 (p = 0,752) :

| nombre | tirages | attendu |
|---|---|---|
| 0 | 43 | 50 |
| 1 | 289 | 299 |
| 2 | 659 | 653 |
| 3 | 676 | 653 |
| 4 | 292 | 299 |
| 5 | 47 | 50 |

## 5. Calendrier : la somme des 5 numéros

Somme moyenne attendue : 127,5. On compare selon le jour, la parité de l'année, les années bissextiles, le mois et l'année. La météo n'est pas testée : je n'ai pas de données météo fiables par jour de tirage.

**jour de la semaine** (p = 0,981) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| mardi | 815 | 127,5 | -0,03 |
| vendredi | 1191 | 127,7 | +0,19 |

**année paire ou impaire** (p = 0,130) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| année paire | 1033 | 126,2 | -1,31 |
| année impaire | 973 | 129,0 | +1,54 |

**année bissextile ou non** (p = 0,005) :

| groupe | tirages | somme moyenne | écart (z) |
|---|---|---|---|
| non bissextile | 1489 | 128,9 | +1,75 |
| bissextile | 517 | 123,8 | -2,71 |

**mois** (p = 0,804) :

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
| décembre | 174 | 126,9 | -0,25 |

**année** (p = 0,661) :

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
| 2026 | 99 | 128,1 | +0,18 |

## 6. Étoiles (12 étoiles, depuis le 2016-09-27)

Attendu : 177,7 fois par étoile. Test d'ensemble : p = 0,137. Étoile la plus extrême : p = 0,214. Retards : p = 0,892. Paires d'étoiles : p = 0,040.

| étoile | sortie | fréquence | écart (z) |
|---|---|---|---|
| 1 | 158 | 14,8 % | -1,62 |
| 2 | 206 | 19,3 % | +2,33 |
| 3 | 200 | 18,8 % | +1,84 |
| 4 | 161 | 15,1 % | -1,37 |
| 5 | 167 | 15,7 % | -0,88 |
| 6 | 193 | 18,1 % | +1,26 |
| 7 | 167 | 15,7 % | -0,88 |
| 8 | 179 | 16,8 % | +0,11 |
| 9 | 178 | 16,7 % | +0,03 |
| 10 | 170 | 15,9 % | -0,63 |
| 11 | 169 | 15,9 % | -0,71 |
| 12 | 184 | 17,3 % | +0,52 |

## Tous les tests

| test | p |
|---|---|
| fréquence des numéros (ensemble) | 0,130 |
| numéro le plus extrême | 0,118 |
| retards des numéros | 0,321 |
| paires de numéros | 0,971 |
| triplets de numéros | 1,000 |
| parité des numéros | 0,304 |
| bas / haut des numéros | 0,752 |
| numéros consécutifs | 0,601 |
| fréquence des étoiles (ensemble) | 0,137 |
| étoile la plus extrême | 0,214 |
| retards des étoiles | 0,892 |
| paires d'étoiles | 0,040 |
| somme des numéros selon : jour de la semaine | 0,981 |
| somme des numéros selon : année paire ou impaire | 0,130 |
| somme des numéros selon : année bissextile ou non | 0,005 |
| somme des numéros selon : mois | 0,804 |
| somme des numéros selon : année | 0,661 |

Lecture : p est la probabilité d'observer un écart au moins aussi grand si les tirages sont équitables. Un p proche de 0,5 est banal ; sur 15 tests, trouver un p de 0,05 quelque part est normal.
