---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 213
---

# Ketys Methods

### Kety's Method (Modified Fick Principle) in Cardiac Physiology

**Kety's method** is an application of the classical **[[Fick principle]]**, utilizing an inert gas to indirectly measure organ-specific blood flow. In the context of cardiac physiology, it is specifically used to determine **coronary blood flow** to the **myocardium**. 

#### Core Concept: The Fick Principle
The fundamental **Fick principle** states that the amount of a substance taken up by an organ per unit of time is equal to the arteriovenous (A-V) concentration difference of that substance multiplied by the blood flow through that organ.

*   **Formula:** `Blood Flow = (Amount of substance taken up by organ / unit time) / (Arterial concentration - Venous concentration)`

#### Kety's Method: Application to the Heart
While the traditional **Fick principle** often uses oxygen (to measure overall **[[cardiac output]]**), **Kety's method** is a modified version that employs an inert gas—typically **[[nitrous oxide]]** ($N_2O$). 

Because the heart muscle extracts $N_2O$ based purely on its diffusion properties and partition coefficient (without metabolizing it), it provides a highly accurate measure of regional **myocardial tissue perfusion**. 

#### Procedure for Measuring Coronary Blood Flow
1. **Gas Inhalation:** The subject inhales a gas mixture containing 15% **nitrous oxide** along with standard air.
2. **Equilibration Phase:** Inhalation continues for approximately 10 minutes until the $N_2O$ is fully distributed in the cardiac tissues according to its partition coefficient.
3. **Blood Sampling:**
   *   **Arterial Sample:** Drawn continuously from any **peripheral artery** to measure the arterial concentration of $N_2O$.
   *   **Venous Sample:** Drawn via a catheter inserted specifically into the **coronary sinus** to measure the venous concentration draining from the heart muscle.
4. **Analysis:** The average arteriovenous concentration difference of $N_2O$ is measured over the entire equilibration period.

> [!warning] Diagram Alert
> A schematic showing a patient inhaling a gas mixture, with lines pointing to a peripheral artery for arterial sampling and a catheter advanced into the right atrium entering the coronary sinus for venous sampling, converging into the Kety's formula.

#### Mathematical Calculation
Using the modified **Fick principle** formula, the **coronary blood flow** (CBF) is calculated as:

$$CBF = \frac{\text{Amount of } N_2O \text{ taken up by the myocardium}}{\text{Average A-V difference of } N_2O \text{ across the heart}}$$

| Variable | Source / Measurement |
| :--- | :--- |
| **Amount of $N_2O$ taken up** | Calculated using the tissue-blood partition coefficient of the inert gas at equilibrium. |
| **Arterial $N_2O$** | Systemic **peripheral artery** sample. |
| **Venous $N_2O$** | **Coronary sinus** sample. |

#### Key Assumptions & Limitations
*   **Representative Effluent:** The primary assumption of applying **Kety's method** to the heart is that the $N_2O$ content of the blood in the **coronary sinus** is representative of the entire **myocardial effluent** (the total venous drainage of the heart).
*   **Tissue Equilibration:** It assumes that the venous blood and the **myocardial tissue** are in complete equilibrium at the end of the 10-minute inhalation period.
*   **Anatomic Limitation:** The **coronary sinus** predominantly drains the left ventricle; therefore, this method heavily reflects **left ventricular blood flow** rather than the right ventricle.

*(Note: While highlighted here for cardiac physiology, the exact same methodology was originally pioneered by Seymour Kety to measure **cerebral blood flow** by sampling venous blood from the **internal jugular bulb**).*

#### Mnemonic
To easily remember the components of the Fick Principle used in Kety's method:
**FICK**
**F**low of blood = 
**I**ntake (Amount of substance taken up by the tissue) / 
**C**oncentration **K**hange (Arterial minus Venous concentration difference)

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
