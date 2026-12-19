---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 198
---
# Peripheral Resistance

**Definition and Hemodynamic Principles**
Peripheral resistance (also known as Total Peripheral Resistance or TPR) is the opposition to blood flow provided by the systemic blood vessels. It is the principal force that the heart must overcome to eject blood into the systemic circulation (representing the cardiac afterload). 
*   **Primary Site:** The arterioles are the major resistance vessels of the body because they possess thick smooth muscle walls, a narrow lumen, and a high resting vasoconstrictor tone.
*   **Mathematical Calculation:** Resistance cannot be measured directly but is calculated from pressure and flow using the formula: $R = \frac{P}{F}$ (Resistance = Pressure / Flow). 
*   **Systemic Formula:** $TPR = \frac{Mean Arterial Pressure (MAP)}{Cardiac Output (CO)}$.
*   **Units:** Measured in $dyne \cdot s/cm^5$ or Peripheral Resistance Units (PRU), where 1 PRU = $1 mmHg / 1 mL/s$.

> [!warning] Diagram Alert
> Schematic diagram showing the sharpest drop in systemic blood pressure occurring across the arterioles, identifying them as the primary site of peripheral resistance

---

### Factors Affecting Peripheral Resistance

According to the Poiseuille-Hagen formula (Poiseuille's Law), resistance in a blood vessel is determined by three physical factors: $R = \frac{8\eta L}{\pi r^4}$.
The factors are blood viscosity ($\eta$), vessel length ($L$), and vessel radius ($r$). Because radius is raised to the fourth power, it is the most powerful determinant of peripheral resistance.

#### 1. Vessel Radius (Vascular Tone)
Slight changes in the caliber of blood vessels cause massive changes in resistance. The radius is dynamically controlled by neural, humoral, and local mechanisms.

*   **Neural Control:** 
    *   The [[Autonomic Nervous System|sympathetic nervous system]] maintains a basal sympathetic tone (vasoconstrictor tone) via continuous low-frequency firing (1-2 impulses per second). 
    *   Release of [[norepinephrine]] from sympathetic nerve endings binds to alpha-1 adrenergic receptors on vascular smooth muscle, causing vasoconstriction and profoundly increasing resistance.
    *   In skeletal muscle, low doses of circulating [[epinephrine]] can bind to beta-2 adrenergic receptors, causing vasodilation and decreasing resistance.
*   **Humoral (Chemical) Control:** 
    *   Various vasoactive substances circulating in the blood or acting locally alter vascular radius.
*   **Local (Metabolic) Control:** 
    *   Accumulation of tissue metabolites overrides neural vasoconstriction (active hyperemia). Factors like decreased $O_2$, increased $CO_2$, increased $H^+$ (decreased pH), increased $K^+$, and [[adenosine]] directly relax vascular smooth muscle, causing profound vasodilation and decreased resistance.

**Table: Chemical Regulators of Vascular Radius (and thus Peripheral Resistance)**

| Effect on Peripheral Resistance | Mediators |
| :--- | :--- |
| **Increase PR (Vasoconstrictors)** | [[Angiotensin\|Angiotensin II]], [[Antidiuretic Hormone\|Vasopressin]] (ADH), Endothelin, Norepinephrine, Urotensin II |
| **Decrease PR (Vasodilators)** | [[Nitric oxide]] (NO), [[Histamine]], [[Bradykinin]], [[Prostaglandins]] (e.g., PGI2), Calcitonin gene-related peptide (CGRP) |

#### 2. Blood Viscosity
Blood viscosity reflects the "thickness" of the blood and determines the friction between blood elements and the vessel wall. 
*   **[[Dengue Syndrome\|Hematocrit]]:** The most important determinant of blood viscosity. An increase in red blood cell count (e.g., [[polycythemia]]) markedly increases viscosity and peripheral resistance. A decrease (e.g., [[Definition and Classification of Anemia|anemia]]) lowers viscosity and resistance.
*   **[[Plasma Proteins]]:** Albumin and globulins also contribute to viscosity, though to a lesser extent than hematocrit.

#### 3. Vessel Length
Resistance is directly proportional to the length of the blood vessel. Although vessel length is generally constant in an adult, conditions like obesity can increase total vascular length (due to added adipose tissue capillary beds), thereby chronically increasing Total Peripheral Resistance.

---

### Pathological and Physiological Variations in TPR

Assuming Mean Arterial Pressure remains constant, [[Cardiac Output]] varies *inversely* with Total Peripheral Resistance. Various clinical conditions chronically alter TPR, thereby forcing a compensatory change in cardiac output:

**Conditions decreasing TPR (Increasing Cardiac Output):**
1.  **[[Vitamin B1|Beriberi]] (Thiamine deficiency):** Causes impaired cellular metabolism and accumulation of local vasodilators, leading to severe generalized vasodilation.
2.  **Arteriovenous fistulas (A-V shunts):** Creates a direct low-resistance bypass between major arteries and veins.
3.  **[[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]]:** Increases basal metabolic rate, leading to greater oxygen consumption and massive release of metabolic vasodilators.
4.  **Anemia:** Decreases blood viscosity and limits oxygen delivery to tissues, resulting in hypoxic vasodilation.

**Conditions increasing TPR (Decreasing Cardiac Output):**
1.  **[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]:** Decreases tissue metabolism and limits the production of local vasodilators.
2.  **Limb Amputation:** Removal of large parallel vascular beds (e.g., both arms and legs) drastically increases the overall resistance of the systemic circuit.

> [!warning] Diagram Alert
> Graph illustrating the reciprocal relationship between Total Peripheral Resistance (x-axis) and Cardiac Output (y-axis), showing specific conditions like Beriberi and Hyperthyroidism on the low-resistance/high-output end, and Hypothyroidism on the high-resistance/low-output end

---
**Mnemonic for Factors of Poiseuille's Law**
To remember the factors that determine Peripheral Resistance: **V R L** (Very Resistance Lumen)
*   **V**iscosity of blood
*   **R**adius of the vessel (Most Important!)
*   **L**ength of the vessel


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
