---
status: pending
tags: []
subject: Physiology
topic: Energy Storage
up: 767
---
# Energy Balance

### Overview of Energy Balance

Energy balance and [[Adipocyte Differentiation|energy homeostasis]] refer to the precise regulation of energy intake, storage, and expenditure to maintain a stable body weight and internal environment. 

#### Energy Input vs. Energy Output
*   **Energy Input (Sources of Fuels)**
    *   **Dietary intake:** Nutrients entering the blood during the digestive/absorption phase (2–3 hours after a meal).
    *   **Stored fuels:** Release of stored energy during the postabsorptive (fasting) stage, such as during sleep or prolonged exercise (e.g., [[glucose]], [[free fatty acids]], [[amino acids]], [[ketone bodies]]).
*   **Energy Output (Expenditure)**
    *   **Resting metabolic rate (RMR):** Accounts for **60%–70%** of total daily energy expenditure.
    *   **Movement/Physical Activity:** Accounts for **25%–30%** of energy expenditure.
*   **Energy Conversion**
    *   The oxidation of fuels produces approximately **60% Heat** (used for temperature regulation) and **40% [[Adenosine Triphosphate|ATP]]**.
    *   **ATP** is the universal cellular energy currency utilized for maintaining structural integrity, differentiated cell functions, growth, division, and responding to stimuli and stress.

> [!warning] Diagram Alert
> Flowchart demonstrating energy input (diet and stored fuels) converging into fuel oxidation, splitting into 60% heat and 40% ATP output, with ATP utilized for various cellular functions.

---

### Central Neural Mechanisms of Energy Homeostasis

The Adrenal Gland serves as the master command center for integrating peripheral signals and adjusting feeding behavior and metabolic rate. The primary site of this regulation is the [[arcuate nucleus]], which projects to the paraventricular nucleus (PVN) and other areas.

#### 1. The Arcuate Nucleus
Contains two distinct populations of neurons with opposing actions on appetite and energy expenditure:

*   **POMC/CART neurons (Anorexigenic/Appetite-Suppressing):**
    *   Produce **[[Pro-opiomelanocortin]] (POMC)** and **Cocaine- and amphetamine-regulated transcript (CART)**.
    *   POMC is cleaved to release **α-melanocyte-stimulating hormone (α-MSH)**.
    *   **Action:** Decreases food intake and increases energy expenditure.
*   **AGRP/NPY neurons (Orexigenic/Appetite-Stimulating):**
    *   Produce **Agouti-related protein (AGRP)** and **Neuropeptide Y (NPY)**.
    *   **Action:** Increases food intake and reduces energy expenditure.

> **Mnemonic:** 
> **POMC/CART** = **P**ortions **O**f **M**eals **C**ontrolled (Decreases appetite)
> **AGRP/NPY** = **A**lways **G**rabbing **R**eally **P**roper **N**utritious **Y**ummies (Increases appetite)

#### 2. The Paraventricular Nucleus (PVN)
*   **Activation by α-MSH:** α-MSH released by POMC neurons binds to and stimulates **[[melanocortin receptors]]** (MCR-3 and MCR-4) located in the PVN.
*   **Downstream Effects:** Activation of MCR-3/MCR-4 stimulates neuronal pathways that project to the **nucleus tractus solitarius (NTS)** in the brainstem, leading to increased [[Autonomic Nervous System|sympathetic nervous system]] activity and an increase in total energy expenditure.
*   **Inhibition by AGRP:** AGRP released by orexigenic neurons acts as a direct antagonist at the MCR-4 receptor, blocking the satiety and energy-burning signals.

---

### Peripheral Signals Regulating Energy Balance

The [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and adipose tissue act as sensory organs that relay the body's nutritional and energy storage status back to the central nervous system. 

#### 1. Short-Term Regulation (Meal-to-Meal Control)
Satiety signals from the GI tract govern individual meal size and duration.
*   **Vagal afferent pathways:** Activated by the mechanical presence of luminal contents (distension), leading to a suppression of meal size.
*   **[[Cholecystokinin#Cholecystokinin|Cholecystokinin]] (CCK):** Released by the intestine in response to the presence of nutrients (especially fats and peptides); acts as a strong satiety hormone to decrease food intake.
*   **Glucagon-like peptide 1 (GLP-1) and [[Peptide YY]] (PYY):** Incretin and satiety hormones released by intestinal L-cells that inhibit food intake. *(Clinical correlation: Exendin-4, a GLP-1 analog, is used therapeutically for weight control and diabetes).*
*   **[[Ghrelin]]:** The primary "hunger hormone." Secreted by the stomach during fasting. It directly activates AGRP/NPY neurons to stimulate food intake. 

#### 2. Long-Term Regulation (Adiposity Signals)
These hormones circulate in proportion to body fat mass and regulate baseline energy stores over weeks to months.
*   **[[Leptin]]:**
    *   Secreted directly by adipocytes (fat cells) in proportion to total fat mass.
    *   **Mechanism of Action:** Binds to the leptin receptor (which signals intracellularly via the JAK2/STAT pathway). 
    *   **Effect:** It strongly inhibits the orexigenic AGRP/NPY neurons and simultaneously stimulates the anorexigenic POMC/CART neurons. The net effect is a reduction in food intake and an increase in energy expenditure.
*   **[[Insulin]]:**
    *   Secreted by pancreatic [[beta cells]] in response to elevated blood glucose and energy surplus.
    *   Like leptin, insulin acts on the arcuate nucleus to inhibit AGRP/NPY neurons and stimulate POMC/CART neurons, suppressing appetite.

| Hormone | Source | Target Neurons | Net Effect on Appetite |
| :--- | :--- | :--- | :--- |
| **Ghrelin** | Stomach | Activates AGRP/NPY neurons | **Increases** (Orexigenic) |
| **Leptin** | Adipocytes | Inhibits AGRP/NPY; Activates POMC/CART neurons | **Decreases** (Anorexigenic) |
| **Insulin** | Pancreas | Inhibits AGRP/NPY; Activates POMC/CART neurons | **Decreases** (Anorexigenic) |
| **CCK, GLP-1, PYY** | Intestines | Activates vagal afferent pathways & POMC/CART | **Decreases** (Anorexigenic) |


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
