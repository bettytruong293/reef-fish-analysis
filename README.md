# Reef Fish Analysis (Work in progress)

How healthy are the fish populations on Australia's reefs, and is that changing?

1. Where are the most fish (biomass per survey), by ecoregion?
2. Is biomass changing over time at the same sites?
3. Are big fish (30 cm+) declining?
4. A data-driven dive guide: where to see the most fish species, the chance of seeing sharks or rays, fish only found in certain regions, and the best sites near Melbourne

Data: IMOS National Reef Monitoring Network, Global reef fish abundance and biomass (Reef Life Survey and partners), via the AODN portal.

FIGURES = Path("../outputs/figures")
FIGURES.mkdir(parents=True, exist_ok=True)
fig.savefig(FIGURES / "q1_biomass_by_ecoregion.png", dpi=150, bbox_inches="tight")