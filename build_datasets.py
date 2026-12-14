#!/usr/bin/env python3
"""
Build tidy docking datasets from the published tables and compute
size-normalised binding metrics (ligand efficiency, LLE inputs).

Source: Tables 1-3 of "Natural BCL11A Inhibitors for HbF Reactivation"
Run:    python analysis/build_datasets.py
"""
import csv, os
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, rdMolDescriptors

CAJANUS = [
 ("Cajaninstilbene acid","CC(=CCC1=C(C=C(C(=C1O)C(=O)O)/C=C/C2=CC=CC=C2)OC)C","9819225",-6.1),
 ("Genistein","C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O","5280961",-6.5),
 ("Biochanin A","COC1=CC=C(C=C1)C2=COC3=CC(=CC(=C3C2=O)O)O","5280373",-6.2),
 ("Formononetin","COC1=CC=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O","5280378",-6.3),
 ("Pinostrobin","COC1=CC(=C2C(=O)C[C@H](OC2=C1)C3=CC=CC=C3)O","73201",-6.2),
 ("Longistylin A","CC(=CCC1=C(C=C(C=C1OC)/C=C/C2=CC=CC=C2)O)C","9900754",-5.7),
 ("Longistylin C","CC(=CCC1=C(C=C(C=C1OC)O)/C=C/C2=CC=CC=C2)C","6446720",-6.1),
 ("Quercetin","C1=CC(=C(C=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O)O","5280343",-7.4),
 ("Kaempferol","C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O","5280863",-6.8),
 ("Luteolin","C1=CC(=C(C=C1C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O)O","5280445",-7.4),
 ("Apigenin","C1=CC(=CC=C1C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O","5280443",-7.1),
 ("Vitexin","C1=CC(=CC=C1C2=CC(=O)C3=C(O2)C(=C(C=C3O)O)[C@H]4[C@@H]([C@H]([C@@H]([C@H](O4)CO)O)O)O)O","5280441",-8.6),
 ("Orientin","C1=CC(=C(C=C1C2=CC(=O)C3=C(O2)C(=C(C=C3O)O)[C@H]4[C@@H]([C@H]([C@@H]([C@H](O4)CO)O)O)O)O)O","5281675",-8.8),
 ("Rutin","C[C@H]1[C@@H]([C@H]([C@H]([C@@H](O1)OC[C@@H]2[C@H]([C@@H]([C@H]([C@@H](O2)OC3=C(OC4=CC(=CC(=C4C3=O)O)O)C5=CC(=C(C=C5)O)O)O)O)O)O)O)O","5280805",-8.3),
 ("Catechin","C1[C@@H]([C@H](OC2=CC(=CC(=C21)O)O)C3=CC(=C(C=C3)O)O)O","9064",-6.9),
 ("Epicatechin","C1[C@H]([C@H](OC2=CC(=CC(=C21)O)O)C3=CC(=C(C=C3)O)O)O","72276",-7.1),
 ("Daidzein","C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3)O)O","5281708",-6.4),
 ("Naringenin","C1[C@H](OC2=CC(=CC(=C2C1=O)O)O)C3=CC=C(C=C3)O","439246",-6.8),
 ("Myricetin","C1=C(C=C(C(=C1O)O)O)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O","5281672",-7.6),
 ("Chlorogenic acid","C1[C@H]([C@H]([C@@H](C[C@@]1(C(=O)O)O)OC(=O)/C=C/C2=CC(=C(C=C2)O)O)O)O","1794427",-7.5),
]

ZANTHOXYLUM = [
 ("Skimmianine","COC1=C(C2=C(C=C1)C(=C3C=COC3=N2)OC)OC","6760",-5.4),
 ("Nitidine","C[N+]1=CC2=CC(=C(C=C2C3=C1C4=CC5=C(C=C4C=C3)OCO5)OC)OC","4501",-7.0),
 ("Chelerythrine","C[N+]1=C2C(=C3C=CC(=C(C3=C1)OC)OC)C=CC4=CC5=C(C=C42)OCO5","2703",-6.3),
 ("Berberine","COC1=C(C2=C[N+]3=C(C=C2C=C1)C4=CC5=C(C=C4CC3)OCO5)OC","2353",-6.3),
 ("Dictamnine","COC1=C2C=COC2=NC3=CC=CC=C31","68085",-5.2),
 ("Magnoflorine","C[N+]1(CCC2=CC(=C(C3=C2[C@@H]1CC4=C3C(=C(C=C4)OC)O)O)OC)C","73337",-6.2),
 ("Fagaridine","C[N+]1=C2C(=C3C=CC(=C(C3=C1)O)OC)C=CC4=CC5=C(C=C42)OCO5","177893",-6.9),
 ("Canthin-6-one","C1=CC=C2C(=C1)C3=C4N2C(=O)C=CC4=NC=C3","97176",-5.9),
 ("Sesamin","C1[C@H]2[C@H](CO[C@@H]2C3=CC4=C(C=C3)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6","72307",-6.9),
 ("Limonene","CC1=CCC(CC1)C(=C)C","22311",-4.8),
 ("Xanthotoxin","COC1=C2C(=CC3=C1OC=C3)C=CC(=O)O2","4114",-5.9),
 ("Bergapten","COC1=C2C=CC(=O)OC2=CC3=C1C=CO3","2355",-5.2),
 ("Imperatorin","CC(=CCOC1=C2C(=CC3=C1OC=C3)C=CC(=O)O2)C","10212",-6.6),
 ("Heraclenin","CC1([C@H](O1)COC2=C3C(=CC4=C2OC=C4)C=CC(=O)O3)C","458010",-6.4),
 ("Seselin","CC1(C=CC2=C(O1)C=CC3=C2OC(=O)C=C3)C","68229",-6.1),
 ("Auraptene","CC(=CCC/C(=C/COC1=CC2=C(C=C1)C=CC(=O)O2)/C)C","1550607",-6.3),
 ("Coumarin","C1=CC=C2C(=C1)C=CC(=O)O2","323",-5.0),
 ("Marmesin","CC(C)([C@@H]1CC2=C(O1)C=C3C(=C2)C=CC(=O)O3)O","334704",-6.4),
 ("Rutaecarpine","C1CN2C(=NC3=CC=CC=C3C2=O)C4=C1C5=CC=CC=C5N4","65752",-6.9),
 ("Zanthoxyline","COC1=C(C=CC2=C3C=CC4=CC5=C(C=C4C3=NC=C21)OCO5)O","179640",-6.7),
]

HEADER = ["compound","plant","pubchem_cid","smiles","binding_affinity_kcal_mol",
          "molecular_weight","heavy_atoms","clogp","hbd","hba","tpsa",
          "rotatable_bonds","lipinski_violations","ligand_efficiency"]

def lipinski_violations(mw, logp, hbd, hba):
    return sum([mw > 500, logp > 5, hbd > 5, hba > 10])

def describe(name, smiles, cid, dg, plant):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError(f"unparseable SMILES for {name}")
    mw   = Descriptors.MolWt(mol)
    ha   = mol.GetNumHeavyAtoms()
    logp = Crippen.MolLogP(mol)
    hbd  = rdMolDescriptors.CalcNumHBD(mol)
    hba  = rdMolDescriptors.CalcNumHBA(mol)
    tpsa = rdMolDescriptors.CalcTPSA(mol)
    rot  = rdMolDescriptors.CalcNumRotatableBonds(mol)
    # Ligand efficiency: binding energy per heavy atom (more negative = better)
    le   = dg / ha
    return [name, plant, cid, smiles, dg,
            round(mw, 2), ha, round(logp, 2), hbd, hba, round(tpsa, 2),
            rot, lipinski_violations(mw, logp, hbd, hba), round(le, 4)]

def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(rows)
    print(f"wrote {path} ({len(rows)} compounds)")

os.makedirs("data", exist_ok=True)

cj = [describe(n, s, c, d, "Cajanus cajan") for n, s, c, d in CAJANUS]
zc = [describe(n, s, c, d, "Zanthoxylum chalybeum") for n, s, c, d in ZANTHOXYLUM]

write("data/cajanus_cajan_docking.csv", sorted(cj, key=lambda r: r[4]))
write("data/zanthoxylum_chalybeum_docking.csv", sorted(zc, key=lambda r: r[4]))

combined = sorted(cj + zc, key=lambda r: r[4])
write("data/all_compounds_ranked.csv", combined)

by_le = sorted(cj + zc, key=lambda r: r[-1])
write("data/all_compounds_by_ligand_efficiency.csv", by_le)

print("\nTop 10 by docking score:")
for r in combined[:10]:
    print(f"  {r[0]:<22} {r[4]:>5}  LE={r[-1]:>7}  HA={r[6]:>3}")
print("\nTop 10 by ligand efficiency:")
for r in by_le[:10]:
    print(f"  {r[0]:<22} {r[4]:>5}  LE={r[-1]:>7}  HA={r[6]:>3}")
