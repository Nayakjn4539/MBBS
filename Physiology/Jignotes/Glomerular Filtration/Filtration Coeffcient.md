---
status: pending
tags: []
subject: Physiology
topic: Glomerular Filtration
up: 320
---

# Filtration Coeffcient

### Filtration Coefficient ($K_f$)

The filtration coefficient ($K_f$) is a key physiological determinant of the Glomerular Filtration Rate (GFR) in the [[kidney]]. It represents the mathematical product of the glomerular capillary permeability (hydraulic conductivity) and the effective surface area available for filtration. 

According to Starling's forces, GFR is calculated as: 
**GFR = $K_f$ × Net Filtration Pressure**

Although hydrostatic pressure gradients and osmotic pressure gradients drive the forces of filtration, the structural integrity and properties of the filtering membrane (which dictate $K_f$) are the most fundamental requirement for normal filtration. 

#### Components of the Filtration Coefficient

**1. Capillary Permeability**
*   Permeability is governed by the specialized architecture of the glomerulo-capsular filtration barrier.
*   This barrier consists of three distinct layers: the fenestrated capillary endothelial cells, the glomerular basement membrane, and the filtration slits formed by the foot processes of the podocytes.
*   It selectively allows the passage of water and solutes based on size and electrical charge. Molecules with an effective molecular radius of 20 to 45 Å and cationic molecules filter easily, whereas large [[plasma proteins]] are restricted.

**2. Effective Surface Area**
*   This refers to the total functional area of the glomerular capillary bed across which fluid can be filtered.
*   The surface area is not static; it is actively and dynamically regulated by mesangial cells located between the glomerular capillaries.

> [!warning] Diagram Alert
> Schematic cross-section of a renal corpuscle highlighting the glomerulo-capsular filtration barrier and the location of mesangial cells between capillary loops, demonstrating how their contraction reduces the capillary surface area.

### Regulation of $K_f$ by Mesangial Cells

Mesangial cells function similarly to smooth muscle cells and play a critical role in the physiological regulation of $K_f$. 
*   **Contraction:** When mesangial cells contract, they pull the glomerular capillaries closer together. This reduces the effective surface area available for filtration, which decreases $K_f$ and consequently lowers GFR.
*   **Relaxation:** When mesangial cells relax, the glomerular capillaries expand, increasing the effective surface area, raising $K_f$, and thereby increasing GFR.

#### Factors Altering Mesangial Cell Activity

The state of mesangial cell contraction is influenced by a variety of vasoactive hormones, autacoids, and signaling molecules.

| Factors Causing Contraction (Decreases $K_f$) | Factors Causing Relaxation (Increases $K_f$) |
| :--- | :--- |
| [[Angiotensin\|Angiotensin II]] | [[Dopamine Precursor - Levodopa\|Dopamine]] |
| [[Norepinephrine]] | [[Atrial natriuretic peptide]] (ANP) |
| Endothelins | [[Adenylyl Cyclase-cAMP System\|cAMP]] |
| [[Antidiuretic Hormone]] (ADH) | Prostaglandin E2 (PGE2) |
| Platelet-derived growth factor (PDGF) | [[Nitric oxide]] |
| [[Platelet activating factor]] (PAF) | [[Bradykinin]] |
| [[Histamine]] | |
| Thromboxane A2 | |
| Prostaglandin F2 (PGF2) | |
| [[Leukotrienes]] | |

*Mnemonic to remember the factors that relax mesangial cells (Increase $K_f$):*
**"DANCING PB"**
*   **D**opamine
*   **A**NP
*   **N**itric Oxide
*   **c**AMP
*   **P**GE2
*   **B**radykinin

### Pathological Alterations in $K_f$

In several clinical conditions, the filtration coefficient is pathologically reduced, leading to a diminished Glomerular Filtration Rate even if the hydrostatic pressure is normal or elevated. 
*   **Decreased Surface Area:** Conditions that destroy the glomerular capillary bed, such as severe [[chronic hypertension]] or [[glomerulonephritis]], reduce the total surface area available for filtration.
*   **Decreased Permeability:** Conditions that cause thickening of the glomerular basement membrane (e.g., [[diabetic nephropathy]]) reduce hydraulic conductivity, directly lowering $K_f$.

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
