# Microstructure Modelling using Voronoi Diagrams

2D Voronoi tessellations as a simple model of polycrystalline microstructures, with yield strength estimated from the Hall-Petch relation.

![Coarse and fine microstructures](microstructures.png)

## Idea
- Seed points represent nucleation sites
- Voronoi cells represent grains
- Cell edges represent grain boundaries

## Method
1. Generate random seeds in a 100 µm × 100 µm domain
2. Compute each cell's area with the shoelace formula (periodic boundaries, so every grain is closed)
3. Convert area to equivalent diameter, d = 2√(A/π)
4. Apply Hall-Petch: σy = σ0 + ky/√d, using the mean d (σ0 = 25 MPa, ky = 0.11 MPa·m^0.5)

## Results (random seed 42)
| Case | Seeds | Grains measured | Mean d (µm) | Yield strength (MPa) |
|---|---|---|---|---|
| Coarse | 15 | 15 | 28.74 | 45.5 |
| Fine | 1200 | 1200 | 3.14 | 87.1 |

Finer grains give a higher yield strength, as Hall-Petch predicts.

## Run
```
pip install -r requirements.txt
python voronoi_hall_petch.py
```

## Limitations
- 2D model with random seeds, one random realisation
- The coarse case has only 15 grains
- Not validated against experimental data
