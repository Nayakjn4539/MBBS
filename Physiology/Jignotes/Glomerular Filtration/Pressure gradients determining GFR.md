---
status: pending
tags: []
subject: Physiology
topic: Glomerular Filtration
up: 315
---
# Pressure gradients determining GFR

### Glomerular Filtration Rate and [[Starling Forces]]

The Glomerular Filtration Rate (GFR) is primarily determined by the net balance of hydrostatic and osmotic pressure gradients across the glomerular capillary membrane. These pressure gradients, which govern the movement of fluid across capillary beds, are collectively known as the Starling forces. Normal physiological filtration is highly dependent on the hydrostatic pressure gradients, which play the biggest role in driving fluid into the capsular space.

> [!warning] Diagram Alert
> Starling forces across the glomerular capillary membrane showing hydrostatic and oncotic pressures

### The Net Filtration Pressure Equation

The net drive for filtration is calculated using the following equation:

**NFP = $P_c$ - ($\Pi_c$ + $P_B$)**

*Note: The oncotic pressure of Bowman's capsule ($\Pi_B$) is normally considered to be 0 mmHg because healthy renal filtration barriers prevent significant amounts of [[plasma proteins]] from entering the ultrafiltrate.*

### The Three Major Pressure Gradients

#### 1. Forces Promoting Filtration
*   **Glomerular capillary hydrostatic pressure ($P_c$):** This is the primary driving force for filtration. It is the blood pressure within the glomerular capillaries pushing fluid out into Bowman's capsule.
    *   *Normal Value:* **60 mmHg**.
    *   *Regulation:* This pressure is tightly regulated by adjusting the resistance in the afferent arteriole and the efferent arteriole. 

#### 2. Forces Opposing Filtration
*   **Glomerular capillary oncotic pressure ($\Pi_c$):** The osmotic pull exerted by plasma proteins (mainly [[albumin]]) within the blood, pulling fluid back into the capillary from the capsular space.
    *   *Normal Value:* **32 mmHg**.
    *   *Dynamics:* This pressure gradually increases as blood moves from the afferent to the efferent end of the capillary. Because protein-free fluid is filtered out, the concentration of proteins left behind in the blood increases, steadily raising the oncotic pull.
*   **Bowman's capsule hydrostatic pressure ($P_B$):** The fluid pressure within Bowman's capsule that pushes fluid back against the glomerular capillaries.
    *   *Normal Value:* **18 mmHg**.

#### Calculation of Net Filtration Pressure (NFP)
Using the standard physiological values:
*   NFP = 60 mmHg - (32 mmHg + 18 mmHg)
*   **NFP = 10 mmHg**

### Summary of Pressure Gradients

| Force | Symbol | Direction | Normal Value (mmHg) |
| :--- | :---: | :--- | :---: |
| Glomerular capillary hydrostatic pressure | $P_c$ | Promotes Filtration (Out of capillary) | 60 |
| Glomerular capillary oncotic pressure | $\Pi_c$ | Opposes Filtration (Into capillary) | 32 |
| Bowman's capsule hydrostatic pressure | $P_B$ | Opposes Filtration (Into capillary) | 18 |
| **Net Filtration Pressure** | **NFP** | **Promotes Filtration** | **10** |

### Factors Altering the Pressure Gradients

Pathological and physiological changes in any of these pressures will directly impact the Glomerular Filtration Rate.

*   **Changes in $P_c$:**
    *   *Afferent arteriolar constriction:* (e.g., via sympathetic [[norepinephrine]]) Decreases blood flow into the glomerulus $\rightarrow$ $\downarrow P_c$ $\rightarrow$ $\downarrow$ GFR.
    *   *Efferent arteriolar constriction:* (e.g., via angiotensin II) Causes blood to pool and back up in the glomerulus $\rightarrow$ $\uparrow P_c$ $\rightarrow$ $\uparrow$ GFR initially.
    *   *Afferent arteriolar dilation:* (e.g., via [[prostaglandins]]) Increases blood flow into the glomerulus $\rightarrow$ $\uparrow P_c$ $\rightarrow$ $\uparrow$ GFR.
*   **Changes in $\Pi_c$:**
    *   *Hypoproteinemia (e.g., [[Primary Biliary Cirrhosis|liver cirrhosis]], [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]], severe burns):* Decreases systemic plasma protein concentration $\rightarrow$ $\downarrow \Pi_c$ $\rightarrow$ $\uparrow$ GFR.
*   **Changes in $P_B$:**
    *   *Urinary tract obstruction (e.g., nephrolithiasis, [[benign prostatic hyperplasia]]):* Causes a backup of fluid in the tubular system $\rightarrow$ $\uparrow P_B$ $\rightarrow$ $\downarrow$ GFR.

### The Filtration Coefficient ($K_f$)

The absolute Glomerular Filtration Rate is a product of the NFP and the Filtration coefficient ($K_f$). 
**GFR = $K_f$ × NFP**

*   $K_f$ is a measure of the capillary permeability and the total surface area available for filtration.
*   Contraction of mesangial cells reduces the surface area of the glomerular capillaries, thereby decreasing $K_f$ and subsequently decreasing GFR. Agents like endothelin and norepinephrine cause mesangial contraction, whereas [[nitric oxide]] and [[atrial natriuretic peptide]] cause relaxation and expansion of the surface area.

> **Mnemonic:** To easily remember how Starling forces dictate fluid movement, remember **"Hydrostatic Pushes, Oncotic Pulls"**.
> *   **$P_c$** *pushes* fluid out of the blood.
> *   **$\Pi_c$** *pulls* fluid into the blood.
> *   **$P_B$** *pushes* fluid out of the capsule.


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
