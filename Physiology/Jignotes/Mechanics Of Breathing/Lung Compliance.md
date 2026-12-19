---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 535
---

# Lung Compliance

**Definition:** 
Lung compliance ($C_L$) is the measure of the distensibility or stretchability of the [[Anantomical development of lungs|lungs]] and the chest wall. It is defined physiologically as the change in lung volume ($\Delta V$) per unit change in transpulmonary pressure ($\Delta P$). 

*Formula:*  
$C = \frac{\Delta V}{\Delta P}$

**Normal Values:**
*   **Lungs alone:** ~200 mL/cm Hâ‚‚O.
*   **Combined lung-thorax system:** ~110 mL/cm Hâ‚‚O (almost exactly half of the lungs alone because the thoracic cage also possesses its own elastic resistance that must be overcome to expand).

### Types of Lung Compliance

| Type | Definition | Clinical Significance |
| :--- | :--- | :--- |
| **Static compliance** | Measured when there is no airflow in or out of the lungs (e.g., holding breath at end-inspiration). | Reflects the pure elastic properties of the lung parenchyma and chest wall. Decreases prominently in [[restrictive lung diseases]]. |
| **Dynamic compliance** | Measured continuously during active rhythmic breathing over a normal lung volume range. | Reflects both elastic resistance and [[airway resistance]]. Drops significantly in [[obstructive lung diseases]] (e.g., [[bronchial asthma]]) due to dynamic airway collapse. |

> [!warning] Diagram Alert
> Pressure-Volume curve of the lung demonstrating hysteresis comparing normal compliance with emphysema and pulmonary fibrosis

### Determinants of Lung Compliance

The overall compliance of the lung is governed by two major physical factors:

1.  **Elastic forces of the lung tissue (approx. 1/3rd of total resistance):** Determined by the intricate meshwork of elastin fibers and collagen fibers in the lung parenchyma. In deflated lungs, these fibers are contracted and kinked; upon inflation, they stretch and exert a powerful elastic recoil force.
2.  **Surface tension forces (approx. 2/3rd of total resistance):** The fluid-air interface inside the [[alveoli]] creates a strong collapsing force due to the attraction of water molecules to each other. If unregulated, this would cause complete alveolar collapse.

### Role of [[Pulmonary Surfactant]]

To prevent the lungs from collapsing entirely due to surface tension, the lungs secrete pulmonary surfactant.

*   **Source:** Synthesized and secreted via exocytosis by Type II alveolar epithelial cells.
*   **Composition:** A complex mixture of lipids (predominantly dipalmitoylphosphatidylcholine, or DPPC), surfactant proteins, and ions.
*   **Functions:**
    *   Markedly reduces alveolar surface tension.
    *   Increases lung compliance, making the lungs significantly easier to inflate.
    *   Prevents alveolar collapse ([[atelectasis]]) at the end of expiration.
    *   Helps keep the alveoli dry, preventing [[Hemodynamic Pulmonary Edema|pulmonary edema]].

### Clinical & Pathophysiological Variations in Compliance

#### 1. Conditions with Decreased Compliance (Stiff Lungs)
*The lung requires significantly greater pressure to inflate to a normal volume. Characterized by a rightward and downward shift on the pressure-volume curve. Commonly seen in restrictive lung diseases*.
*   **Pulmonary fibrosis**: Excessive collagen and fibrous tissue deposition throughout the interstitium.
*   **Alveolar edema**: Fluid accumulation in the interstitial space and alveoli.
*   **Hyaline membrane disease / Infant respiratory distress syndrome (IRDS)**: Deficiency of pulmonary surfactant in premature infants leading to massive micro-atelectasis.
*   **Atelectasis**: Collapsed alveoli are extremely hard to pop open initially.
*   **Chest wall deformities**: Conditions like kyphoscoliosis mechanically limit thoracic expansion.

#### 2. Conditions with Increased Compliance (Flabby Lungs)
*The lung easily inflates but has lost its vital elastic recoil, making expiration difficult and leading to air trapping and premature airway closure. Characterized by a leftward and upward shift on the pressure-volume curve. Commonly seen in obstructive pulmonary diseases*.
*   **[[Emphysema]]**: Progressive destruction of alveolar walls and the underlying elastic tissue framework.
*   **Aging**: Natural loss of elastic tissue and recoil over a lifespan.

---
**Mnemonic for Decreased Lung Compliance:**
Think of a **"STIFF"** lung that is hard to inflate:
*   **S** - **Surfactant** deficiency (IRDS)
*   **T** - **Tissue fibrosis** (Pulmonary fibrosis, [[Asbestosis]])
*   **I** - **Infections** (Severe [[pneumonia]])
*   **F** - **Fluid buildup** (Pulmonary edema)
*   **F** - **Frame restrictions** (Chest wall abnormalities like severe kyphoscoliosis)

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
