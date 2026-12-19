---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 7
---

# Plasma Membrane

### Structure and Composition of the Plasma Membrane

The plasma membrane is a highly dynamic and complex structure that serves as the boundary of the cell, protecting it from the external environment while facilitating nutrient acquisition and cellular communication. 

*   **Fluid Bilayer:** It is composed of a fluid bilayer of amphipathic phospholipids. 
*   **Molecular Orientation:** The hydrophilic head groups face the aqueous environments (extracellular fluid and cytosol), whereas the hydrophobic lipid tails interact with each other internally.
*   **Permeability Barrier:** This unique hydrophobic core forms a strict barrier to the passive diffusion of large or charged molecules.
*   **Asymmetry and Heterogeneity:** The composition of the lipid bilayer is remarkably heterogeneous and asymmetric. Specific [[phospholipids]] preferentially associate with either the extracellular or the cytosolic faces of the membrane.
*   **Protein-Lipid Interactions:** Proper localization of these lipids is critical for cellular health, as specific phospholipids actively interact with particular membrane proteins to modify their cellular distribution and function.

> [!warning] Diagram Alert
> Fluid mosaic model of the plasma membrane showing the asymmetric phospholipid bilayer, hydrophilic heads, hydrophobic tails, and embedded transmembrane proteins

### Pathological Alterations of the Plasma Membrane

#### 1. Cell Injury and [[Cell Death#Necrosis|Necrosis]]
Damage to the plasma membrane is a central feature of irreversible cell injury and necrosis.
*   **Loss of Homeostasis:** Severe membrane damage results in the loss of ion homeostasis and cellular swelling.
*   **Leakage of Cellular Contents:** When the membrane ruptures, intracellular enzymes and proteins leak into the extracellular space and bloodstream. 
*   **Clinical Biomarkers:** This membrane leakage provides the basis for crucial diagnostic blood tests. For example, the necrosis of cardiac muscle cells leads to the release of [[cardiac troponins]] (e.g., cTnT and cTnI), serving as early biomarkers for an acute myocardial infarction. 

#### 2. [[Apoptosis]]
In contrast to necrosis, the plasma membrane undergoes distinct functional but non-rupturing changes during apoptosis (genetically programmed cell death).
*   **Structural Integrity:** The plasma membrane remains completely intact, preventing the leakage of cellular contents and avoiding an inflammatory response.
*   **"Eat Me" Signals:** The membrane undergoes critical surface alterations. [[Phosphatidylserine]], normally restricted to the inner cytosolic leaflet, flips to the outer leaflet. This externalization is recognized by [[macrophages]] to facilitate rapid [[Phagocytosis|phagocytosis]].

#### 3. Membrane Receptors and Infectious Diseases
The plasma membrane expresses specific surface proteins that normally function as receptors for host factors, but these are frequently hijacked by pathogens—a concept known as viral tropism.
*   **HIV Entry:** The [[human immunodeficiency virus]] (HIV) utilizes its gp120 envelope glycoprotein to specifically bind to the CD4 receptor on the plasma membrane of [[T lymphocytes]] and macrophages, along with co-receptors like CXCR4 or CCR5.
*   **EBV Entry:** [[Epstein-Barr virus]] (EBV) targets [[B cells]] by binding to the complement receptor 2 (CR2 or CD21) on their surface.

#### 4. Red Blood Cell Membrane Disorders
The structural integrity of the [[Hemoglobin|erythrocyte]] heavily depends on specific interactions between its plasma membrane and the underlying cytoskeleton.
*   **Normal Structure:** The lipid bilayer is anchored to the cytoskeleton via a protein network involving spectrin (α and β chains), ankyrin, band 3, protein 4.1, and glycophorin A.
*   **Hereditary Spherocytosis:** Genetic defects most commonly in ankyrin (or spectrin, band 3, protein 4.2) cause the membrane to become unstable, leading to surface area loss and the formation of rigid spherocytes that are prematurely destroyed in the spleen.

> **Mnemonic for RBC Membrane Cytoskeleton Proteins:**
> **S**ome **P**eople **A**lways **B**reak **G**lasses
> **S**pectrin, **P**rotein 4.1, **A**nkyrin, **B**and 3, **G**lycophorin

### Comparison of the Plasma Membrane in Cell Death

| Feature | Necrosis | Apoptosis |
| :--- | :--- | :--- |
| **Membrane Integrity** | Damaged / Ruptured | Intact but altered |
| **Leakage of Contents** | Present (leads to systemic biomarkers) | Absent |
| **Phosphatidylserine Flip**| Irrelevant (cell bursts) | Present ("Eat me" signal) |
| **Inflammatory Response**| Present (due to leaked contents/DAMPs) | Absent (rapid phagocytosis) |

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
