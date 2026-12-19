---
status: pending
tags: []
subject: Physiology
topic: Alveolar Ventilation And Gas Exchange In Lungs
up: 544
---

# Diffusion Gradient

### Definition of Diffusion Gradient
The diffusion gradient (or partial pressure gradient) is the difference in the partial pressure of a specific gas between the alveolar air and the blood in the pulmonary capillaries. It provides the primary driving force for the movement of gases across the [[alveolar-capillary membrane]] (or respiratory membrane) via simple, passive diffusion. Gases always move from an area of higher partial pressure to an area of lower partial pressure.

> [!warning] Diagram Alert
> partial pressure gradients of oxygen and carbon dioxide across the respiratory membrane showing alveolar and capillary values

### Normal Partial Pressures and Gradients
The efficiency of gas exchange is highly dependent on the absolute values of the gases in different compartments.

| Gas | Inspired Air (mmHg) | Alveolar Air (mmHg) | Venous Blood (mmHg) | Arterial Blood (mmHg) |
| :--- | :--- | :--- | :--- | :--- |
| **Oxygen ($O_2$)** | 158 | 100 | 40 | 95 |
| **[[Carbon Dioxide Transport in Blood\|Carbon dioxide]] ($CO_2$)** | 0.3 | 40 | 46 | 40 |
| **Nitrogen ($N_2$)** | 596 | 573 | 573 | 573 |
| **Water vapor ($H_2O$)** | 5.7 | 47 | 47 | 47 |

#### 1. The Oxygen Gradient
*   **Alveolar $PO_2$:** 100 mmHg
*   **Pulmonary capillary (venous) $PO_2$:** 40 mmHg
*   **Oxygen gradient:** 100 mmHg - 40 mmHg = **60 mmHg**
*   **Direction:** This large 60 mmHg gradient rapidly drives oxygen from the [[alveoli]] into the pulmonary capillaries to oxygenate the red blood cells. 

#### 2. The Carbon Dioxide Gradient
*   **Pulmonary capillary (venous) $PCO_2$:** 46 mmHg
*   **Alveolar $PCO_2$:** 40 mmHg
*   **Carbon dioxide gradient:** 46 mmHg - 40 mmHg = **6 mmHg**
*   **Direction:** Despite the relatively small pressure difference (6 mmHg), carbon dioxide efficiently diffuses from the blood into the alveoli to be exhaled. This is due to its extremely high [[diffusion coefficient]] and lipid solubility (it is approximately 20 times more soluble than $O_2$).

### Fick's Law of Diffusion
The rate of gas transfer across the respiratory membrane is mathematically described by Fick's law of diffusion.

**Formula:** $V_{gas} = \frac{A \times D \times (P_1 - P_2)}{T}$

*   **$V_{gas}$** = Rate of gas diffusion
*   **$A$** = Surface area of the membrane
*   **$D$** = Diffusion coefficient of the gas
*   **$P_1 - P_2$** = Diffusion gradient (Pressure difference)
*   **$T$** = Thickness of the membrane

> [!warning] Diagram Alert
> layers of the alveolar-capillary respiratory membrane illustrating the path of gas diffusion from the alveolus to the red blood cell

### Factors Affecting Gas Exchange
Based on Fick's law, several physiological and pathological factors influence the diffusion of gases:

#### 1. Pressure Gradient ($\Delta P$)
*   **Directly Proportional:** The larger the gradient, the faster the diffusion.
*   **Clinical Alterations:** The $O_2$ gradient decreases during exposure to high altitude (reduced inspired $PO_2$) or alveolar hypoventilation, leading to [[hypoxic hypoxia]]. 

#### 2. Surface Area of Respiratory Membrane ($A$)
*   **Directly Proportional:** The normal human lung provides a massive total surface area of approximately 70 $m^2$ for optimal gas exchange.
*   **Clinical Alterations:** The surface area is pathologically decreased in conditions like:
    *   **[[Emphysema]]:** Destruction of the alveolar walls and merging of alveoli.
    *   **[[Lung resection]]:** Surgical removal of lung tissue.
    *   Chronic smoking.

#### 3. Thickness of the Respiratory Membrane ($T$)
*   **Inversely Proportional:** The normal alveolocapillary membrane is extremely thin (0.2 to 0.6 $\mu m$) to allow rapid diffusion.
*   **Clinical Alterations:** The diffusion distance increases, thereby severely impairing gas exchange, in conditions such as:
    *   **[[Hemodynamic Pulmonary Edema|Pulmonary edema]]:** Accumulation of fluid in the interstitial space or alveoli.
    *   **Pulmonary fibrosis / [[Asbestosis]]:** Thickening and scarring of the lung interstitium.

#### 4. Diffusion Coefficient / Solubility ($D$)
*   **Directly Proportional:** The diffusion coefficient depends on the lipid solubility of the gas (directly proportional) and its molecular weight (inversely proportional).
*   **Significance:** Because $CO_2$ has a much higher solubility in biological fluids compared to $O_2$, it diffuses significantly faster. Therefore, diffusion-impairing diseases (like pulmonary fibrosis) typically cause hypoxemia (low oxygen) long before they cause [[hypercapnia]] (high carbon dioxide).

### Diffusing Capacity of the Lungs
*   The overall ability of the respiratory membrane to exchange a gas between the alveoli and the blood is measured as the **[[diffusing capacity]]**.
*   In clinical settings, this is most commonly assessed using the **Diffusing capacity for carbon monoxide ($DL_{CO}$)** test, because the uptake of carbon monoxide is entirely diffusion-limited, providing an excellent index of the membrane's integrity.

***

**Mnemonic to remember factors affecting diffusion rate across the respiratory membrane:**
**P A S T**
*   **P** = **P**ressure gradient ($P_1 - P_2$)
*   **A** = **A**rea of the respiratory membrane
*   **S** = **S**olubility (Diffusion coefficient)
*   **T** = **T**hickness of the membrane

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
