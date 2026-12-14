# Data dictionary

All CSVs share the same schema. Rows are sorted by `binding_affinity_kcal_mol`
(most negative first), except `all_compounds_by_ligand_efficiency.csv`, which is
sorted by `ligand_efficiency`.

| Column | Units | Source | Description |
|---|---|---|---|
| `compound` | — | Paper, Tables 1–2 | Common name of the phytochemical |
| `plant` | — | Paper | *Cajanus cajan* or *Zanthoxylum chalybeum* |
| `pubchem_cid` | — | PubChem | Compound identifier; `https://pubchem.ncbi.nlm.nih.gov/compound/<cid>` |
| `smiles` | — | PubChem | Canonical SMILES used for ligand preparation |
| `binding_affinity_kcal_mol` | kcal/mol | AutoDock Vina 1.2.0 | Best-pose binding affinity against BCL11A. More negative = stronger predicted binding |
| `molecular_weight` | g/mol | RDKit | Average molecular weight |
| `heavy_atoms` | count | RDKit | Non-hydrogen atom count |
| `clogp` | — | RDKit (Crippen) | Calculated octanol–water partition coefficient |
| `hbd` | count | RDKit | Hydrogen-bond donors |
| `hba` | count | RDKit | Hydrogen-bond acceptors |
| `tpsa` | Å² | RDKit | Topological polar surface area |
| `rotatable_bonds` | count | RDKit | Rotatable bond count |
| `lipinski_violations` | count (0–4) | Computed | Violations of MW ≤ 500, cLogP ≤ 5, HBD ≤ 5, HBA ≤ 10 |
| `ligand_efficiency` | kcal/mol/atom | Computed | `binding_affinity_kcal_mol ÷ heavy_atoms`. More negative = better. ≤ −0.30 is the conventional lead-likeness guide |

## Provenance notes

- Binding affinities are transcribed from the published tables; they are **not** re-docked here.
- Descriptors are computed fresh from the SMILES by `analysis/build_datasets.py` and are therefore
  reproducible but may differ slightly from the SwissADME values quoted in the paper, which uses its
  own descriptor implementations.
- `clogp` here is the RDKit Crippen estimate, not SwissADME's consensus LogP.
- Lipinski violations are recomputed from RDKit descriptors rather than copied from SwissADME.

## Known caveat

Raw Vina scores are not size-normalised. The three highest-scoring compounds are also the three largest,
and their ligand efficiencies fall below the conventional lead-likeness threshold. Read
`binding_affinity_kcal_mol` and `ligand_efficiency` together, never the former alone.
