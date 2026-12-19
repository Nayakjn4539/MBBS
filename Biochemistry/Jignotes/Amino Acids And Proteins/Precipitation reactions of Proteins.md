---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 67
---

# Precipitation reactions of Proteins

### Mechanisms of Protein Precipitation
[[Protein|Proteins]] exist in a stable colloidal solution in biological fluids due to two primary stabilizing factors:
1.  **Hydration Shell:** A layer of water molecules (water envelope) surrounding the polar groups of the protein.
2.  **Surface Charge:** Proteins carry a net positive or net negative electrical charge depending on the pH of the medium, which causes electrostatic repulsion between molecules, keeping them in solution.

Precipitation occurs when either the hydration shell is removed (dehydration) or the surface charges are neutralized, leading to diminished protein-protein repulsion and subsequent molecular aggregation. 

> [!warning] Diagram Alert
> Flowchart showing the two main mechanisms of protein precipitation: Charge Neutralization (altering pH, adding heavy metals, adding alkaloidal reagents) and Dehydration (adding neutral salts, adding organic solvents)

---

### Classification of Precipitation Reactions

#### 1. Precipitation by Charge Neutralization
Neutralizing the surface charges of proteins removes the electrostatic repulsion between molecules, causing them to aggregate and precipitate out of the solution.

**A. Precipitation at Isoelectric pH**
*   At the isoelectric pH (pI), the number of positive charges exactly equals the number of negative charges on the protein, making the net charge zero.
*   At this specific pH, protein-protein repulsion is minimized, resulting in maximum precipitation and minimum solubility.

**B. Precipitation by Heavy Metal Ions (Positive Ions)**
*   **Mechanism:** In an alkaline medium (pH > isoelectric pH), proteins lose protons and act as negatively charged anions (proteinates). When positively charged heavy metal ions (such as PbÂ²âº, HgÂ²âº, FeÂ³âº, ZnÂ²âº, CdÂ²âº, Agâº) are added, they electrostatically bind to the negatively charged carboxylate groups to form insoluble metal proteinates.
*   **Examples of Reagents:** Mercuric nitrate, Zinc sulfate, Lead acetate, Silver nitrate, Ferric chloride.
*   **Clinical Application:** 
    *   **Antidote for Poisoning:** In cases of heavy metal poisoning (e.g., [[mercury poisoning]]), raw egg white (rich in [[albumin]]) or [[milk]] is administered. The toxic heavy metals precipitate the dietary proteins in the stomach rather than the tissues. The resulting precipitate must be removed via an emetic or stomach tube before the metal is digested and absorbed.
    *   **Cauterization:** Silver nitrate (AgNOâ‚ƒ) is used in cauteries to arrest bleeding by locally precipitating tissue proteins.

**C. Precipitation by Alkaloidal or Anionic Reagents (Negative Ions)**
*   **Mechanism:** In an acidic medium (pH < isoelectric pH), proteins gain protons and act as positively charged cations. Negatively charged anions from alkaloidal reagents combine with the positively charged amino groups of the protein to form thick, flocculent precipitates (e.g., protein-picrate, protein-tungstate).
*   **Examples of Reagents:** Tungstic acid, phosphotungstic acid, trichloroacetic acid (TCA), picric acid, sulfosalicylic acid, tannic acid.
*   **Clinical Application:**
    *   **Deproteinization of Blood:** Trichloroacetic acid (TCA) and tungstic acid are routinely used in the clinical laboratory to prepare a protein-free filtrate from [[blood]] or other biological fluids before analyzing constituents like [[Blood glucose homeostasis|blood sugar]] or urea.
    *   **Leather Industry:** Tannic acid is widely used in the tanning process to precipitate proteins in animal hides.

#### 2. Precipitation by Dehydration (Removal of Hydration Shell)
Removing the water envelope around the protein molecules forces the proteins to interact with each other, aggregate, and precipitate.

**A. Precipitation by Neutral Salts (Salting Out)**
*   **Mechanism:** The addition of high concentrations of neutral salts strips the hydration shell away from the proteins because the salt ions have a higher affinity for water. This diminished water availability causes protein-protein interactions to increase, leading to precipitation.
*   **Reagents Used:** Ammonium sulfate, sodium sulfate.
*   ***Note on Salting In:*** Conversely, the addition of very *small* quantities of neutral salts actually *increases* the solubility of proteins by diminishing protein-protein interactions, a phenomenon known as salting in.

**B. Precipitation by Organic Solvents**
*   **Mechanism:** Organic solvents reduce the dielectric constant of water, severely decreasing the water available to hydrate the proteins and effectively stripping the water envelope. 
*   **Reagents Used:** Alcohol, General Anaesthetics, acetone.
*   **Clinical Application:**
    *   **Disinfectants:** Surgical spirit (typically containing around 20% to 70% alcohol) is applied to the skin as a disinfectant. It rapidly precipitates the structural and functional proteins of bacteria, leading to cellular death.

---

### Summary Table of Protein Precipitation Methods

| Mechanism Category | Specific Method | pH Requirement | Reagents / Effectors | Key Clinical / Industrial Application |
| :--- | :--- | :--- | :--- | :--- |
| **Charge Neutralization** | Heavy Metal Precipitation | Alkaline (pH > pI) | PbÂ²âº, HgÂ²âº, Agâº, ZnÂ²âº | Antidote for heavy metal poisoning (using egg white); Cauterization (AgNOâ‚ƒ) |
| **Charge Neutralization** | Alkaloidal Reagent Precipitation | Acidic (pH < pI) | TCA, Tungstic acid, Tannic acid | Deproteinization of blood for lab analysis; Leather tanning |
| **Charge Neutralization** | Isoelectric Precipitation | At exact pI | Adjusting pH medium | Maximum precipitation during protein isolation |
| **Dehydration** | Salting Out | Neutral | Ammonium sulfate, Sodium sulfate | Fractionation and purification of [[plasma proteins]] |
| **Dehydration** | Organic Solvent Precipitation | Neutral | Alcohol, Acetone, Ether | Disinfectant action (e.g., surgical spirit killing bacteria) |

---

**Mnemonic to Remember Precipitation Reagents:**
**"S.O.S. H.A.P."** (Proteins send an SOS when they precipitate!)
*   **S**alts (Neutral)
*   **O**rganic **S**olvents
*   **H**eavy metals
*   **A**lkaloidal reagents
*   **P**H (Isoelectric)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
