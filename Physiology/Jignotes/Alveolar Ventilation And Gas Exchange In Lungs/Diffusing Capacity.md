---
status: pending
tags: []
subject: Physiology
topic: Alveolar Ventilation And Gas Exchange In Lungs
up: 546
---

# Diffusing Capacity

### Diffusing Capacity ($D_L$)

Diffusing capacity is defined as the volume of a gas that diffuses through the respiratory membrane each minute for a partial pressure gradient of 1 mmHg. It serves as a vital clinical and physiological index to evaluate the ability of the lungs to transfer gases (primarily oxygen and carbon dioxide) between the inhaled air in the [[alveoli]] and the red blood cells in the pulmonary capillaries.

> [!warning] Diagram Alert
> Fick's law of diffusion showing the relationship between alveolar surface area, membrane thickness, and partial pressure gradient

### Factors Affecting Diffusing Capacity 
The transfer of gases across the alveolo-capillary membrane is governed by **Fick's Law of Diffusion**. The equation for the volume of gas diffusing per unit time ($V_{gas}$) is:

**$V_{gas} = \frac{A \times D \times (P_1 - P_2)}{T}$**

*   **A = Surface Area:** The total surface area of the respiratory membrane is normally about 70 $m^2$. Diffusing capacity is directly proportional to the surface area.
*   **T = Membrane Thickness:** Normal thickness is minimal to allow rapid exchange. Diffusing capacity is inversely proportional to membrane thickness.
*   **D = [[Diffusion Coefficient]]:** This depends on the molecular weight and solubility of the specific gas. For instance, carbon dioxide ($CO_2$) is approximately 20 times more soluble than oxygen ($O_2$), allowing it to diffuse much more rapidly across the membrane.
*   **$(P_1 - P_2)$ = Partial Pressure Gradient:** The driving force for gas exchange. For oxygen, the gradient between the alveolar air and pulmonary capillary blood is typically around 60 mmHg (100 mmHg in alveoli vs. 40 mmHg in capillaries).

### Normal Values
*   **Diffusing Capacity for Oxygen ($D_{LO_2}$):** The normal resting diffusing capacity for oxygen in a healthy young man is approximately **21 mL/min/mmHg**.
*   **Diffusing Capacity for Carbon Monoxide ($D_{LCO}$):** Evaluated clinically and normally ranges from **17 to 25 mL/min/mmHg** at rest. The diffusion coefficient for $O_2$ is 1.23 times that of $CO$, which explains the mathematical conversion between the two values ($17 \times 1.23 \approx 21$).

### Measurement of Diffusing Capacity (DLCO Test)
Measuring oxygen diffusion directly is technically difficult, so [[carbon monoxide]] ($CO$) is used clinically to assess diffusing capacity. 

*   **Mechanism:** CO is used because its affinity for [[hemoglobin]] is extremely high (approximately 210 times greater than that of oxygen). Because CO binds so rapidly to hemoglobin, the partial pressure of dissolved CO in the plasma remains near zero. Thus, the uptake of CO is purely **diffusion-limited** rather than perfusion-limited.
*   **Procedure (Single-Breath Technique):** A patient inhales a small, safe concentration of CO (e.g., 0.3%), holds their breath for 10 seconds, and then exhales. The difference between the inhaled and exhaled CO partial pressures reflects the amount of gas absorbed and determines the $D_{LCO}$.

### Clinical Variations in Diffusing Capacity

#### 1. Decreased Diffusing Capacity (Diffusion Block)
A decrease in diffusing capacity leads to a diffusion block, which limits gas transfer and frequently presents with hypoxemia. 

**Due to Decreased Surface Area:**
*   **[[Emphysema]]:** Destruction of the alveolar walls reduces the total surface area available for gas exchange.
*   **Pulmonary Embolism:** Obstruction of pulmonary blood flow leaves ventilated alveoli unperfused, functioning as physiological dead space.
*   **[[Lung Resection]]:** Surgical removal of lung tissue directly removes available alveolar-capillary units.

**Due to Increased Membrane Thickness:**
*   **Pulmonary Edema:** Accumulation of fluid in the interstitial space increases the diffusion distance.
*   **Pulmonary Fibrosis:** Fibrotic scarring and deposition of collagen thicken the alveolar-capillary membrane.
*   **[[Asbestosis]] and [[Sarcoidosis]]:** Both cause interstitial lung disease, resulting in thickened membranes and diffusion impairment.

#### 2. Increased Diffusing Capacity
*   **Exercise:** During strenuous physical activity, the overall diffusing capacity can increase significantly. This occurs primarily due to the recruitment (opening) of previously dormant pulmonary capillaries and the dilation of already open capillaries, which massively expands the functional surface area for gas exchange.

| Parameter Altered | Pathological/Physiological Condition | Effect on $D_L$ |
| :--- | :--- | :--- |
| **Surface Area ($\downarrow$)** | Emphysema, Pulmonary Embolism, Lung Resection | Decreases |
| **Membrane Thickness ($\uparrow$)** | Pulmonary Fibrosis, Pulmonary Edema, Asbestosis | Decreases |
| **Surface Area ($\uparrow$)** | Exercise (capillary recruitment) | Increases |

> **Mnemonic for Causes of Decreased Diffusing Capacity: "FATED"**
> *   **F**ibrosis (increased thickness)
> *   **A**irway wall destruction (Emphysema)
> *   **T**hickness increase (Pulmonary Edema)
> *   **E**mbolism (loss of perfusion area)
> *   **D**ecreased surface area (Resection/Tumors)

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
