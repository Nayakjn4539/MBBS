---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1512
---

# Ficks method

### The [[Fick Principle]]

The **Fick Principle**, introduced by Adolph Eugen Fick in 1870, is a fundamental hemodynamic concept based on the law of conservation of mass. It states that the amount of a substance taken up by an organ (or the whole body) per unit of time is equal to the arteriovenous concentration difference of that substance multiplied by the blood flow to that organ. 

**General Formula:**
*   **Blood Flow** = (Amount of substance taken up by tissue per unit time) / (Arterial concentration - Venous concentration)

**Mnemonic:**
**FICK**: **F**low **I**s **C**onsumption over **K**oncentration difference.

---

### Measurement of [[Cardiac Output]] (Direct Fick Method)

To measure the overall cardiac output (the total blood flow from the left ventricle into the systemic circulation), the body's total oxygen consumption is utilized as the measured substance.

**Formula for Cardiac Output:**
*   **Cardiac Output** = Oxygen Consumption / ($[O_2]_{arterial}$ - $[O_2]_{venous}$)

**Parameters and Measurement Techniques:**
1.  **Oxygen Consumption ($VO_2$)**: Measured by analyzing the volume and oxygen content of expired air over a specific time interval using a spirometer or Douglas bag. The normal resting value is approximately **250 mL/min**.
2.  **Arterial Oxygen Content ($[AO_2]$)**: Systemic arterial blood has effectively the same oxygen content throughout the body. A sample is obtained via needle puncture from any peripheral artery (e.g., radial or femoral artery). The normal value is roughly **0.20 mL $O_2$/mL blood** (or 200 mL/L).
3.  **Mixed Venous Oxygen Content ($[VO_2]$)**: This represents the oxygen content of blood returning to the lungs. It is obtained by passing a flexible cardiac catheter (such as a Swan-Ganz catheter) through a peripheral vein, into the right atrium, right ventricle, and finally into the pulmonary artery. The normal value is approximately **0.15 mL $O_2$/mL blood** (or 150 mL/L).

**Example Calculation:**
*   Cardiac Output = 250 mL/min / (0.20 mL/mL - 0.15 mL/mL)
*   Cardiac Output = 250 / 0.05 = **5000 mL/min** (or **5 L/min**)

> [!warning] Diagram Alert
> schematic diagram illustrating the Fick principle for measuring cardiac output, showing the lungs, oxygen consumption entering the alveoli, and the resulting arterial and mixed venous oxygen concentrations in the corresponding blood vessels

---

### Measurement of Coronary Blood Flow (Indirect Fick Method / Kety's Method)

Because the heart muscle extracts oxygen and metabolites constantly, measuring coronary blood flow directly is challenging without open-heart surgery. Instead, a modified Fick principle known as **Kety's method** is employed, utilizing an inhaled inert gas rather than oxygen. 

**Procedure:**
1.  The subject inhales a mixture of air containing a known concentration of an inert gas, typically **15% [[nitrous oxide]] ($N_2O$)**, for about 10 minutes until the gas distributes in the tissues based on its partition coefficient.
2.  Arterial blood samples are continuously collected from a peripheral artery to determine the arterial concentration of $N_2O$.
3.  Venous blood samples are simultaneously collected from the **coronary sinus** (via a specialized venous catheter) to determine the myocardial venous concentration of $N_2O$.

**Formula for Coronary Flow:**
*   **Coronary Blood Flow** = (Amount of $N_2O$ taken up by the myocardium) / (Arterio-venous difference of $N_2O$ concentration)

---

### Measurement of Cerebral Blood Flow

Kety's method is also the gold standard for measuring cerebral blood flow in clinical physiology. 

**Procedure:**
1.  The subject breathes a 15% nitrous oxide mixture for 10 minutes.
2.  The arterial sample is collected from any peripheral artery.
3.  The cerebral venous sample is collected from the **internal jugular bulb**.
4.  Alternatively, radioactive isotopes like **radioactive Xenon ($^{133}Xe$)** can be injected into the carotid artery, and regional blood flow is calculated by monitoring the washout of the radioactive tracer using scintillation detectors over the skull.

---

### Summary of Fick's Method Applications

| Application | Measured Substance | Arterial Sample Site | Venous Sample Site |
| :--- | :--- | :--- | :--- |
| **Cardiac Output** | Oxygen ($O_2$) | Any peripheral artery | Pulmonary artery (Mixed venous) |
| **Coronary Blood Flow** | Nitrous oxide ($N_2O$) | Any peripheral artery | Coronary sinus |
| **Cerebral Blood Flow** | Nitrous oxide ($N_2O$) | Any peripheral artery | Internal jugular bulb |
| **Renal Blood Flow** | Para-aminohippuric acid (PAH) | Any peripheral artery | Renal vein |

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
