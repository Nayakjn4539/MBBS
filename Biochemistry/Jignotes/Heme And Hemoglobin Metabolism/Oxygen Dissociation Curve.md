---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 594
---

# Oxygen Dissociation Curve

### Definition and Basics

The oxygen dissociation curve (ODC) is a graphical representation that describes the binding ability of [[hemoglobin]] with oxygen at different partial pressures of oxygen (pO2). It plots the percentage saturation of hemoglobin (Y-axis) against the partial pressure of oxygen (X-axis). 

*   **In the Lungs:** Oxygen concentration is high (pO2 ~100 mm Hg), and hemoglobin becomes virtually 100% saturated (loading of O2).
*   **In Peripheral Tissues:** Oxygen concentration is low (pO2 ~40 mm Hg in resting tissue, ~20 mm Hg in active muscle), causing oxyhemoglobin to release its oxygen for oxidative metabolism (unloading of O2).

### Shapes of the Dissociation Curves

> [!warning] Diagram Alert
> Oxygen dissociation curves for hemoglobin and myoglobin showing sigmoidal and hyperbolic shapes respectively

*   **Hemoglobin:** Exhibits a **sigmoidal curve** (S-shaped). This reflects [[cooperative binding]] (or heme-heme interaction). The binding of an oxygen molecule at one heme group increases the oxygen affinity of the remaining heme groups in the same tetrameric molecule.
*   **[[Myoglobin]]:** Exhibits a **hyperbolic curve**. Myoglobin reversibly binds a single molecule of oxygen and does not exhibit cooperativity. It has a higher oxygen affinity at all pO2 values compared to hemoglobin, making it unsuitable for oxygen transport but well-suited for oxygen storage in muscle tissue.

### The P50 Value

The **P50 value** represents the partial pressure of oxygen required to achieve 50% saturation of the oxygen-binding sites.
*   The **higher the oxygen affinity** (tighter binding), the **lower the P50**.
*   **Myoglobin P50:** ~1 mm Hg (very high affinity).
*   **Hemoglobin P50:** ~26 mm Hg (lower affinity, allows for release in tissues).

### Structural Basis of Oxygen Binding

Hemoglobin exists in two interchangeable structural conformations:
1.  **Tense form (T form / T state):** The deoxygenated form of hemoglobin. The two αβ dimers interact via a network of ionic bonds and hydrogen bonds that constrain the polypeptide chains. This is the **low-oxygen-affinity form**.
2.  **Relaxed form (R form / R state):** The oxygenated form. Binding of oxygen causes the rupture of some ionic and hydrogen bonds, allowing the subunits to move more freely. This is the **high-oxygen-affinity form**. 

### Factors Shifting the Oxygen Dissociation Curve

Shifts in the oxygen dissociation curve reflect changes in hemoglobin's affinity for oxygen, optimizing O2 delivery under various physiological conditions. 

**Mnemonic for Right Shift:** **"CADET, face Right!"**
A shift to the right is caused by an increase in:
**C** = [[Carbon Dioxide Transport in Blood|Carbon dioxide]] (pCO2)
**A** = Acid (Decreased pH / Increased H+)
**D** = [[2,3-Bisphosphoglycerate]] (2,3-BPG or 2,3-DPG)
**E** = Exercise (Increases metabolic demand, temperature, and acid)
**T** = Temperature

| Factor | Shift to the Right (Decreased Affinity) | Shift to the Left (Increased Affinity) |
| :--- | :--- | :--- |
| **Physiological Goal** | Enhances O2 **unloading** to peripheral tissues | Enhances O2 **loading** or restricts release |
| **pH / H+** | ↓ pH (Increased Acidity / ↑ H+) | ↑ pH (Decreased Acidity / ↓ H+) |
| **pCO2** | ↑ pCO2 | ↓ pCO2 |
| **Temperature** | ↑ Temperature (e.g., active muscle, fever) | ↓ Temperature (e.g., relative hypothermia) |
| **2,3-Bisphosphoglycerate** | ↑ 2,3-BPG (e.g., high altitude, anemia) | ↓ 2,3-BPG |
| **Hemoglobin variants** | --- | Fetal hemoglobin (HbF) |
| **Toxins** | --- | [[Carbon monoxide]] (CO) |

### Key Modulators of Oxygen Affinity

#### 1. The Bohr Effect
The [[Bohr effect]] reflects the phenomenon where the oxygen affinity of hemoglobin decreases in response to a lowered pH (increased H+ concentration) and increased pCO2.
*   **Mechanism:** Deoxyhemoglobin (T state) has a greater affinity for protons than oxyhemoglobin. Ionizable groups, such as specific histidine side chains, become protonated in an acidic environment and form ionic bonds (salt bridges). These salt bridges specifically stabilize the Tense form of hemoglobin, causing a decrease in oxygen affinity and promoting O2 release to metabolizing tissues.

#### 2. Role of 2,3-Bisphosphoglycerate (2,3-BPG)
2,3-Bisphosphoglycerate is a byproduct of the glycolytic pathway in red blood cells (via the [[Rapoport-Luebering cycle]]). 
*   **Mechanism:** One molecule of 2,3-BPG binds tightly to the central cavity of the hemoglobin tetramer in its deoxygenated T form. It forms salt bridges with positively charged amino acids (valine, lysine, and histidine) of the β-globin chains.
*   By stabilizing the T state, 2,3-BPG drastically decreases the oxygen affinity of hemoglobin (shifts the curve to the right). Upon oxygenation in the lungs, the T state transitions to the R state, and the central cavity narrows, expelling the 2,3-BPG.

#### 3. Fetal Hemoglobin (HbF)
Fetal hemoglobin (α2γ2) exhibits a characteristic left shift compared to adult hemoglobin (HbA, α2β2).
*   **Mechanism:** The γ-chains of HbF lack some of the positively charged histidine residues found in the β-chains of HbA (they have a neutral serine residue instead). Consequently, HbF binds 2,3-Bisphosphoglycerate very weakly.
*   Because 2,3-BPG cannot effectively stabilize the T state of HbF, HbF maintains a **higher oxygen affinity** than HbA. This facilitates the efficient transfer of oxygen from maternal blood to fetal blood across the placenta.

#### 4. Carbon Monoxide (CO)
Carbon monoxide competes with oxygen for binding to the heme iron, forming carboxyhemoglobin. 
*   **Mechanism:** CO binds reversibly but with an affinity approximately 200 times greater than that of oxygen. 
*   When CO binds to one or more heme sites, it shifts the conformation of the remaining subunits to the R state. This dramatically increases the oxygen affinity of the remaining unoccupied heme groups.
*   As a result, the oxygen dissociation curve shifts strictly to the left and loses its sigmoidal shape (becomes more hyperbolic). Hemoglobin becomes unable to effectively unload oxygen to the tissues, resulting in severe, life-threatening tissue hypoxia even if the total oxygen content of the blood appears normal.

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
