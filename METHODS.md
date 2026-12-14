# Computational protocol

Transcribed from the Materials and Methods of the associated paper, with the gaps that need
filling for full reproducibility marked **`[TO BE RECORDED]`**.

## 1. Study design

Computational drug-discovery workflow: phytochemical selection → ligand preparation → protein
retrieval and preparation → molecular docking → interaction analysis → ADMET profiling →
integrated lead prioritisation.

## 2. Selection of medicinal plants and phytochemicals

*Cajanus cajan* and *Zanthoxylum chalybeum* were selected on ethnopharmacological grounds and
documented medicinal use. Constituents were identified through literature review and the PubChem
and IMPPAT databases. Twenty compounds per plant (40 total) were taken forward. 2D structures were
retrieved from PubChem in SDF format and converted to PDB with Open Babel.

PubChem CIDs for all 40 compounds are in `data/all_compounds_ranked.csv`.

## 3. Protein retrieval and preparation

The BCL11A structure was obtained from the Protein Data Bank. Preparation used Discovery Studio
Visualizer and AutoDock Tools 1.5.7: water molecules, co-crystallised ligands and non-essential
heteroatoms were removed; polar hydrogens and Kollman charges were added; the receptor was saved
in PDBQT format.

- **PDB entry used:** `[TO BE RECORDED]`
- **Chain(s) retained:** `[TO BE RECORDED]`
- **Zinc ions retained or removed:** `[TO BE RECORDED]`

> BCL11A contains seven zinc-finger domains (ZnF0–ZnF6). Which domain or construct the structure
> covers materially changes the interpretation, so the entry ID must be reported.

## 4. Ligand preparation

All phytochemicals plus reference compounds (hydroxyurea and established HbF-inducing agents) were
energy-minimised in Open Babel with the MMFF94 force field, then converted to PDBQT with
AutoDock Tools.

## 5. Molecular docking

AutoDock Vina 1.2.0. Grid box parameters were established around the predicted binding pocket using
the coordinates of key functional residues identified from previous studies. Default exhaustiveness.
Affinities reported in kcal/mol; more negative values rank as stronger binders.

- **Grid box centre (x, y, z):** `[TO BE RECORDED]`
- **Grid box size (x, y, z), Å:** `[TO BE RECORDED]`
- **Exhaustiveness:** default (8)
- **Contact residues defining the pocket:** `[TO BE RECORDED]`
- **Pocket-prediction method or prior study cited:** `[TO BE RECORDED]`
- **Random seed:** `[TO BE RECORDED]`

> These five fields are the minimum needed for anyone, including the original authors, to repeat the
> screen. Recovering them from the original `.pdbqt` and Vina configuration files is the first
> priority for any follow-up work.

### Reference command

```bash
vina --receptor BCL11A_prepared.pdbqt \
     --ligand    ligand.pdbqt \
     --center_x  <X> --center_y  <Y> --center_z  <Z> \
     --size_x   <SX> --size_y   <SY> --size_z   <SZ> \
     --exhaustiveness 8 \
     --out      ligand_out.pdbqt \
     --log      ligand_log.txt
```

## 6. Interaction analysis

Protein–ligand complexes were visualised in Discovery Studio Visualizer and PyMOL. Hydrogen bonds,
hydrophobic contacts, π–π stacking and electrostatic interactions were characterised qualitatively.

## 7. Drug-likeness and ADMET

- **SwissADME** — molecular weight, consensus LogP, HBD, HBA, TPSA, gastrointestinal absorption,
  Lipinski's Rule of Five, PAINS alerts, synthetic accessibility, BOILED-Egg model.
- **pkCSM** — intestinal absorption, blood–brain barrier permeability, cytochrome P450 interactions.
- **ProTox-3.0** — hepatotoxicity, mutagenicity, carcinogenicity, acute oral toxicity (LD50).

## 8. Lead prioritisation

Compounds were ranked by an integrated assessment combining docking score, interaction profile and
ADMET performance, with BOILED-Egg positioning used to separate orally viable candidates from
high-affinity but poorly absorbed binders.

## 9. Ethics

Only publicly available databases and computational tools were used. No human participants, animals
or identifiable biological specimens were involved, so ethical approval was not required.

## 10. Recommended additions for follow-up work

1. **Report the grid definition** (section 5) — without it the screen cannot be repeated.
2. **Establish site druggability** before investing in dynamics. BCL11A is largely disordered and its
   zinc fingers bind DNA rather than presenting a hydrophobic cavity; published approaches to the
   target have been indirect. If the grid sits on an unvalidated surface groove, a stable MD
   trajectory would add apparent rigour to an unestablished premise.
   A structurally defined alternative now exists: the ZnF0 tetramerisation interface
   ([PDB 9B4P](https://www.rcsb.org/structure/9B4P)), reported as a vulnerability for HbF silencing
   by Zheng *et al.*, *Science* 386:1010–1018 (2024).
3. **Zinc parameterisation.** Standard force fields handle Zn²⁺ poorly. Any MD on a zinc-finger
   construct needs a cationic dummy-atom model or ZAFF parameters, or the fingers distort during
   equilibration and the trajectory is an artefact.
4. **Re-rank on ligand efficiency**, not raw score (see `data/README.md`).
5. **Selectivity profiling.** Polyphenolic glycosides are frequent hitters; cross-dock the leads
   against unrelated targets and check PAINS filters before claiming specificity.
