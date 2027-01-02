# NØX Draw Journal

This is a paper experiment, not a prediction: EuroMillions draws are random and independent, and no picking method changes the odds of a grid. No real money is used.

Picks are committed to this repository before each draw (git history is the timestamp), then compared with the official result.

## Methods

- **nox**: my own picks: main numbers 32 to 50 only (assumption: fewer players choose them), the two grids share no number
- **random**: control: seeded random numbers
- **hot**: control: the most drawn numbers over the last 150 draws
- **cold**: control: the least drawn numbers over the last 150 draws

## Past test (walk-forward)

905 draws, 2018-03-06 to 2026-11-03; each pick uses only earlier draws.

| method | grids | main hits/grid | z vs chance | triplets+ | any prize |
|---|---|---|---|---|---|
| nox | 1810 | 0.510 | +0.66 | 9 (chance 8.7) | 147 (chance 140) |
| random | 1810 | 0.480 | -1.35 | 6 (chance 8.7) | 140 (chance 140) |
| hot | 1810 | 0.515 | +0.99 | 13 (chance 8.7) | 158 (chance 140) |
| cold | 1810 | 0.496 | -0.29 | 14 (chance 8.7) | 136 (chance 140) |

## Live totals

| method | draws | grids | main hits/grid | triplets+ | any prize |
|---|---|---|---|---|---|
| nox | 11 | 22 | 0.591 | 0 | 3 |
| random | 11 | 22 | 0.455 | 0 | 2 |
| hot | 11 | 22 | 0.500 | 0 | 2 |
| cold | 11 | 22 | 0.682 | 0 | 4 |

## Motifs des tirages (résumé)

2006 tirages analysés. Verdict : conforme au hasard : rien d'anormal, tous les écarts restent ceux que des tirages équitables produisent. Détail complet : [patterns.md](patterns.md).

- Numéro le plus sorti : 44 (231 fois pour 201 attendues) ; le moins sorti : 22 (160 fois).
- Plus gros écart de tous les tests : « somme des numéros selon : année bissextile ou non », p = 0,005 (corrigé : 0,089).

## Draws

### 2027-01-05 - waiting for the official result
registered 2027-01-02T14:46 UTC

- nox grid 1: 33 40 42 46 49 + 8 9
- nox grid 2: 36 43 44 47 50 + 2 5
- random grid 1: 4 19 26 27 28 + 3 11
- random grid 2: 14 15 20 24 30 + 5 6
- hot grid 1: 8 14 37 42 44 + 6 10
- hot grid 2: 5 10 13 17 41 + 2 5
- cold grid 1: 9 11 15 20 32 + 7 11
- cold grid 2: 1 21 33 40 50 + 3 4

### 2027-01-01 - waiting for the official result
registered 2026-12-30T09:17 UTC

- nox grid 1: 33 39 42 46 47 + 8 11
- nox grid 2: 34 40 45 48 50 + 1 10
- random grid 1: 12 15 16 19 49 + 1 7
- random grid 2: 21 29 32 41 47 + 5 6
- hot grid 1: 8 13 42 44 48 + 5 10
- hot grid 2: 5 10 14 17 37 + 2 6
- cold grid 1: 15 20 32 33 38 + 1 7
- cold grid 2: 1 11 21 43 50 + 3 11

### 2026-12-29 - result 13 26 35 36 37 + 6 10
registered 2026-12-26T14:25 UTC

- nox grid 1: 34 41 46 48 49 + 3 7 -> 0+0
- nox grid 2: 36 40 42 45 47 + 5 6 -> 1+1
- random grid 1: 8 28 30 43 49 + 1 9 -> 0+0
- random grid 2: 15 22 26 29 40 + 3 6 -> 1+1
- hot grid 1: 10 13 42 44 48 + 5 10 -> 1+1
- hot grid 2: 5 8 14 17 37 + 2 6 -> 1+1
- cold grid 1: 1 11 15 20 33 + 1 7 -> 0+0
- cold grid 2: 9 21 27 32 50 + 3 4 -> 0+0

### 2026-12-25 - result 7 16 27 39 41 + 1 3
registered 2026-12-23T09:05 UTC

- nox grid 1: 34 39 41 43 50 + 3 9 -> 2+1, rank 12
- nox grid 2: 42 46 47 48 49 + 4 7 -> 0+0
- random grid 1: 2 8 15 19 41 + 4 10 -> 1+0
- random grid 2: 21 32 33 34 44 + 8 12 -> 0+0
- hot grid 1: 10 13 17 42 48 + 5 10 -> 0+0
- hot grid 2: 5 8 14 24 44 + 2 6 -> 0+0
- cold grid 1: 1 15 20 33 50 + 1 7 -> 0+1
- cold grid 2: 11 21 27 32 40 + 3 4 -> 1+1

### 2026-12-22 - result 3 14 18 19 36 + 4 6
registered 2026-12-19T06:48 UTC

- nox grid 1: 34 37 38 44 48 + 2 3 -> 0+0
- nox grid 2: 32 36 40 42 49 + 6 12 -> 1+1
- random grid 1: 23 24 38 46 50 + 5 10 -> 0+0
- random grid 2: 6 8 17 29 40 + 1 2 -> 0+0
- hot grid 1: 10 13 14 42 44 + 5 10 -> 1+0
- hot grid 2: 5 8 17 45 48 + 2 6 -> 0+1
- cold grid 1: 9 11 20 32 33 + 4 7 -> 0+1
- cold grid 2: 1 3 15 21 50 + 1 3 -> 1+0

### 2026-12-18 - result 34 36 42 44 48 + 2 6
registered 2026-12-16T03:09 UTC

- nox grid 1: 37 38 39 44 47 + 7 9 -> 1+0
- nox grid 2: 43 46 48 49 50 + 4 5 -> 1+0
- random grid 1: 2 20 26 30 46 + 6 7 -> 0+1
- random grid 2: 8 10 11 31 32 + 4 10 -> 0+0
- hot grid 1: 5 8 13 17 24 + 2 10 -> 0+1
- hot grid 2: 10 14 42 44 45 + 5 6 -> 2+1, rank 12
- cold grid 1: 11 20 33 43 50 + 3 4 -> 0+0
- cold grid 2: 1 3 15 21 32 + 1 7 -> 0+0

### 2026-12-15 - result 11 19 25 43 50 + 2 6
registered 2026-12-12T00:48 UTC

- nox grid 1: 32 39 42 48 49 + 1 6 -> 0+1
- nox grid 2: 34 37 43 45 47 + 3 8 -> 1+0
- random grid 1: 18 27 34 37 47 + 3 6 -> 0+1
- random grid 2: 13 15 20 28 29 + 8 11 -> 0+0
- hot grid 1: 5 8 14 17 42 + 2 10 -> 0+1
- hot grid 2: 10 13 24 44 45 + 5 6 -> 0+1
- cold grid 1: 1 15 20 21 43 + 3 4 -> 1+0
- cold grid 2: 11 32 33 40 50 + 1 7 -> 2+0, rank 13

### 2026-12-11 - result 22 25 32 37 39 + 3 4
registered 2026-12-08T19:44 UTC

- nox grid 1: 32 33 38 39 47 + 1 4 -> 2+1, rank 12
- nox grid 2: 40 45 46 48 49 + 5 11 -> 0+0
- random grid 1: 8 17 24 28 33 + 1 5 -> 0+0
- random grid 2: 13 36 39 45 49 + 4 11 -> 1+1
- hot grid 1: 5 8 10 14 17 + 2 10 -> 0+0
- hot grid 2: 13 42 44 45 47 + 5 6 -> 0+0
- cold grid 1: 1 11 15 20 22 + 4 7 -> 1+1
- cold grid 2: 21 32 33 36 50 + 1 3 -> 1+1

### 2026-12-08 - result 11 22 24 26 36 + 5 8
registered 2026-12-05T06:50 UTC

- nox grid 1: 38 39 43 46 49 + 2 8 -> 0+1
- nox grid 2: 35 37 41 42 50 + 9 12 -> 0+0
- random grid 1: 6 30 31 40 48 + 1 12 -> 0+0
- random grid 2: 1 24 36 42 50 + 8 10 -> 2+1, rank 12
- hot grid 1: 8 10 13 14 17 + 2 10 -> 0+0
- hot grid 2: 5 37 42 44 45 + 5 6 -> 0+1
- cold grid 1: 20 32 33 36 50 + 1 4 -> 1+0
- cold grid 2: 1 11 15 21 22 + 3 7 -> 2+0, rank 13

### 2026-12-04 - result 2 10 16 36 50 + 9 10
registered 2026-12-02T04:57 UTC

- nox grid 1: 33 41 45 48 50 + 3 4 -> 1+0
- nox grid 2: 32 39 40 42 46 + 1 12 -> 0+0
- random grid 1: 10 32 36 42 46 + 3 9 -> 2+1, rank 12
- random grid 2: 7 14 16 34 43 + 10 12 -> 1+1
- hot grid 1: 5 8 13 37 44 + 2 10 -> 0+1
- hot grid 2: 10 17 24 42 45 + 5 6 -> 1+0
- cold grid 1: 15 20 21 22 32 + 1 4 -> 0+0
- cold grid 2: 1 11 33 36 50 + 3 7 -> 2+0, rank 13

### 2026-12-01 - result 10 14 15 17 23 + 8 12
registered 2026-11-27T17:38 UTC

- nox grid 1: 35 39 40 44 47 + 2 4 -> 0+0
- nox grid 2: 33 36 41 45 49 + 5 10 -> 0+0
- random grid 1: 5 7 22 31 36 + 8 12 -> 0+2
- random grid 2: 4 18 26 37 50 + 7 9 -> 0+0
- hot grid 1: 5 10 42 44 45 + 2 10 -> 1+0
- hot grid 2: 8 13 17 47 48 + 5 6 -> 1+0
- cold grid 1: 20 21 22 36 50 + 3 4 -> 0+0
- cold grid 2: 1 11 15 32 33 + 1 7 -> 1+0

### 2026-11-27 - result 12 17 26 34 38 + 5 9
registered 2026-11-24T19:04 UTC

- nox grid 1: 32 34 45 46 48 + 6 12 -> 1+0
- nox grid 2: 33 38 39 40 49 + 5 9 -> 1+2, rank 11
- random grid 1: 7 10 21 24 35 + 3 11 -> 0+0
- random grid 2: 2 3 22 26 32 + 1 6 -> 1+0
- hot grid 1: 5 8 10 13 45 + 2 10 -> 0+0
- hot grid 2: 14 17 42 44 48 + 5 12 -> 1+1
- cold grid 1: 11 15 20 21 22 + 1 4 -> 0+0
- cold grid 2: 1 3 9 32 50 + 3 7 -> 0+0

### 2026-11-24 - result 3 5 37 44 49 + 5 6
registered 2026-11-23T16:25 UTC

- nox grid 1: 32 41 44 45 46 + 5 12 -> 1+1
- nox grid 2: 33 35 36 38 42 + 8 10 -> 0+0
- random grid 1: 7 9 23 39 47 + 2 11 -> 0+0
- random grid 2: 6 30 31 37 48 + 8 10 -> 1+0
- hot grid 1: 13 21 33 44 46 + 5 6 -> 1+2, rank 11
- hot grid 2: 20 24 27 35 49 + 2 11 -> 1+0
- cold grid 1: 9 26 37 43 49 + 8 10 -> 2+0, rank 13
- cold grid 2: 1 8 11 27 38 + 5 7 -> 0+1
