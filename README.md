# Natural BCL11A Inhibitors for HbF Reactivation

**A computational drug-discovery screen of African medicinal plants for fetal haemoglobin-inducing leads**

Molecular docking, protein–ligand interaction profiling and ADMET prediction of 40 phytochemicals from
*Cajanus cajan* and *Zanthoxylum chalybeum* against BCL11A — the master transcriptional repressor of
fetal haemoglobin (HbF) — as an affordable, natural-product route to HbF reactivation in sickle cell disease.

Presented at the **Sickle Cell Disease African Scientific Symposium 2026** (Xcene Research, Ilorin, Nigeria).

📄 **Paper:** [ResearchGate](https://www.researchgate.net/publication/411116150_Natural_BCL11A_Inhibitors_for_HbF_Reactivation_A_Computational_Drug-Discovery_Screen_of_African_Medicinal_Plants_for_Fetal_Hemoglobin-Inducing_Leads)
🖼️ **Poster:** [`docs/XCENE_Poster.pdf`](docs/XCENE_Poster.pdf)

<p align="center">
  <a href="docs/XCENE_Poster.pdf">
    <img src="docs/poster-preview.png" alt="Natural BCL11A Inhibitors for HbF Reactivation — symposium poster" width="750">
  </a>
  <br>
  <sub><i>Click the poster for the full-resolution PDF.</i></sub>
</p>

---

## Why BCL11A

Sickle cell disease arises from a single point mutation in *HBB*, producing haemoglobin S, which polymerises
under deoxygenated conditions and drives erythrocyte sickling, haemolysis and vaso-occlusion. More than
300,000 children are born with SCD each year and over 75% of those births occur in sub-Saharan Africa.

Fetal haemoglobin inhibits HbS polymerisation, and BCL11A silences HbF after birth. Gene-editing therapies
that disrupt BCL11A reactivate HbF effectively but depend on *ex vivo* cell manipulation and marrow
transplant, placing them out of reach for most African patients. That gap motivates the search for
orally available small molecules, and medicinal plants are a plausible starting library.

## Repository contents

```
├── data/
│   ├── cajanus_cajan_docking.csv                  20 compounds, ranked
│   ├── zanthoxylum_chalybeum_docking.csv          20 compounds, ranked
│   ├── all_compounds_ranked.csv                   all 40, by docking score
│   ├── all_compounds_by_ligand_efficiency.csv     all 40, size-normalised
│   └── README.md                                  data dictionary
├── analysis/
│   └── build_datasets.py                          regenerates every CSV from source tables
├── docs/
│   ├── XCENE_Poster.pdf                           symposium poster
│   └── METHODS.md                                 full computational protocol
├── CITATION.cff
└── LICENSE
```

Every CSV carries the compound name, plant source, PubChem CID, canonical SMILES, the AutoDock Vina
binding affinity, and RDKit-computed physicochemical descriptors (MW, cLogP, HBD, HBA, TPSA, rotatable
bonds, Lipinski violations, heavy-atom count and ligand efficiency).

## Headline results

Binding affinities spanned −4.8 to −8.8 kcal/mol across the 40 compounds.

| Rank | Compound | Plant | ΔG (kcal/mol) |
|---|---|---|---|
| 1 | Orientin | *C. cajan* | −8.8 |
| 2 | Vitexin | *C. cajan* | −8.6 |
| 3 | Rutin | *C. cajan* | −8.3 |
| 4 | Myricetin | *C. cajan* | −7.6 |
| 5 | Chlorogenic acid | *C. cajan* | −7.5 |
| 6 | Quercetin | *C. cajan* | −7.4 |
| 7 | Nitidine | *Z. chalybeum* | −7.0 |
| 8 | Fagaridine | *Z. chalybeum* | −6.9 |
| 9 | Sesamin | *Z. chalybeum* | −6.9 |
| 10 | Rutaecarpine | *Z. chalybeum* | −6.9 |

*C. cajan* glycosylated flavonoids supplied the strongest raw binders; *Z. chalybeum* alkaloids combined
moderate affinity with markedly better predicted oral pharmacokinetics. Orientin, Vitexin and Nitidine were
the integrated leads after ADMET weighting.

## Size-normalised reanalysis (added in this repository)

Raw docking scores are not normalised for molecular size: a large, flexible ligand with many hydrogen-bond
donors accumulates favourable contact terms almost anywhere on a protein surface. **Ligand efficiency**
(ΔG ÷ heavy-atom count) corrects for this, and useful lead-like compounds generally reach −0.30 kcal/mol
per heavy atom or better.

| Compound | ΔG | Heavy atoms | Ligand efficiency |
|---|---|---|---|
| Rutin | −8.3 | 43 | **−0.19** |
| Orientin | −8.8 | 32 | **−0.28** |
| Vitexin | −8.6 | 31 | **−0.28** |
| Nitidine | −7.0 | 26 | **−0.27** |
| Apigenin | −7.1 | 20 | −0.36 |
| Luteolin | −7.4 | 21 | −0.35 |
| Quercetin | −7.4 | 22 | −0.34 |
| Myricetin | −7.6 | 23 | −0.33 |

The three top-ranked compounds fall **below** the lead-likeness threshold once size is accounted for, while
smaller aglycone flavonoids such as apigenin and luteolin score better per atom. The glycoside advantage
in the raw ranking is substantially a molecular-weight effect — consistent with the independent observation
in the paper that those same glycosides carry low predicted GI absorption and Lipinski violations.
Anyone extending this work should treat the aglycones as serious candidates rather than mid-table entries.

## Methods

Full protocol in [`docs/METHODS.md`](docs/METHODS.md). In summary:

| Stage | Tool |
|---|---|
| Phytochemical selection | PubChem, IMPPAT, literature review |
| Format conversion & minimisation | Open Babel (MMFF94) |
| Protein & ligand preparation | AutoDock Tools 1.5.7, Discovery Studio Visualizer |
| Molecular docking | AutoDock Vina 1.2.0 |
| Interaction analysis | Discovery Studio Visualizer, PyMOL |
| Drug-likeness / ADMET | SwissADME, pkCSM, ProTox-3.0 |
| Lead prioritisation | BOILED-Egg model + integrated ranking |

## Limitations

Stated in the paper and restated here, because they bound what these numbers can support:

- Findings are **entirely *in silico***. They prioritise candidates; they do not demonstrate biological activity.
- Docking treats the receptor as essentially **rigid**, so it captures none of BCL11A's conformational
  flexibility. Molecular dynamics and MM/GBSA free-energy calculations are required before these poses
  can be called stable.
- Predicted ADMET is not measured ADMET. Metabolic stability, plasma protein binding, CYP interactions,
  clearance, distribution and toxicity all need experimental work.
- **Off-target effects were not assessed.** Polyphenols in particular are well-documented frequent hitters
  in both docking and biochemical assays; selectivity profiling is essential.
- BCL11A is a largely disordered zinc-finger transcription factor whose zinc-finger domains bind DNA rather
  than presenting a classical hydrophobic cavity. Published approaches to the target have accordingly been
  indirect — nanobody-based degraders, the ZnF0 tetramerisation interface
  ([PDB 9B4P](https://www.rcsb.org/structure/9B4P), Zheng *et al.*, *Science* 2024), and molecular glue
  degraders of the surrogate factor WIZ (Ting *et al.*, *Science* 2024). **The druggability of the site
  targeted here is therefore an open question**, and any follow-up should begin by establishing and
  reporting the exact PDB entry, grid-box coordinates and contact residues used.

## Reproducing the datasets

```bash
git clone https://github.com/deleopemipo001-yachty/bcl11a-phytochemical-screen.git
cd bcl11a-phytochemical-screen
pip install rdkit
python analysis/build_datasets.py
```

Docking itself is reproduced by retrieving each ligand from PubChem by CID, minimising with Open Babel
(MMFF94), and running AutoDock Vina 1.2.0 against the prepared BCL11A receptor using the grid parameters
recorded in `docs/METHODS.md`.

## Authors and contributions

**Symposium poster** (Sickle Cell Disease African Scientific Symposium 2026):
Adebiyi A.O., Abdulrauf A., Ayandiran A.O., Kamaldeen K.O., Yinusa Z., Tijani K.H., Sulyman A.O.,
Adeosun M.O., Amoo A.H., Amao B.A., Zakariyah W.J.

**Presenting author:** Ayandiran Abdul-Waliyy Onaopemipo
([ORCID 0009-0008-1530-1726](https://orcid.org/0009-0008-1530-1726)) — presented the work at the
symposium.

**Manuscript author list:** see the
[published version on ResearchGate](https://www.researchgate.net/publication/411116150_Natural_BCL11A_Inhibitors_for_HbF_Reactivation_A_Computational_Drug-Discovery_Screen_of_African_Medicinal_Plants_for_Fetal_Hemoglobin-Inducing_Leads).

**This repository** is compiled and maintained by Ayandiran Abdul-Waliyy Onaopemipo. The dataset
assembly (`analysis/build_datasets.py`), the computed physicochemical descriptors, and the
size-normalised ligand-efficiency reanalysis documented above are additions made here and do not
appear in the original paper. The docking affinities themselves are the product of the collaborative
work credited above.

Acknowledgements: UNIX Bioinformatic Unit, Ilorin, for technical support, and Xcene Research for
hosting the symposium.

## Citation

See [`CITATION.cff`](CITATION.cff), or cite the paper directly:

> Adebiyi, A. O., Abdulrauf, A., Lawal, I. A., Atoyebi, A. T., Amoo, H. A., Kabirat, K., Olowolayemo, K. O.,
> Hamzat, F. O., Ibrahim, S. O., Eze, S. M., & Dare, B. J. *Natural BCL11A Inhibitors for HbF Reactivation:
> A Computational Drug-Discovery Screen of African Medicinal Plants for Fetal Hemoglobin-Inducing Leads.*

## License

Code in `analysis/` is released under the MIT License. Data and documentation are released under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE).
