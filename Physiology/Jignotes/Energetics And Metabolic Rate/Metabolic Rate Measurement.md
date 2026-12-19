---
status: pending
tags: []
subject: Physiology
topic: Energetics And Metabolic Rate
up: 771
---

# Metabolic Rate Measurement

### Overview of Metabolic Rate

The metabolic rate refers to the total amount of energy released in the body per unit of time as a result of cellular chemical reactions. Because the ultimate byproduct of these reactions is heat, metabolic rate is fundamentally a measurement of the body's rate of heat production.

#### Components of [[Work of Breathing#Energy Expenditure|Energy Expenditure]]
Total energy output is partitioned into four major, measurable physiological components:
1.  **[[Basal Metabolic Rate]] (BMR):** The energy required for the essential, life-sustaining metabolic functions of the body at rest. 
2.  **Physical Activity:** Includes both volitional exercise and non-exercise physical activity.
3.  **[[Thermogenic Effect of Food]]:** The energy required for digesting, absorbing, and processing ingested nutrients.
4.  **[[Thermoregulation]]:** The energy expended to maintain a stable body temperature in varying environmental conditions.

---

### Methods of Metabolic Rate Measurement

> [!warning] Diagram Alert
> flowchart showing the difference between direct calorimetry (measuring heat production directly in a chamber) and indirect calorimetry (measuring oxygen consumption and carbon dioxide production to calculate energy expenditure)

#### 1. [[Direct Calorimetry]]
*   **Mechanism:** Measures the actual heat produced by the body over a given period.
*   **Application:** The subject is placed in a specially constructed insulated chamber. The heat released by the body warms the air and water circulating through the chamber walls, allowing for the direct calculation of total energy expenditure. 
*   **Limitations:** It is highly accurate but technically difficult, expensive, and impractical for routine clinical or standard laboratory use.

#### 2. [[Indirect Calorimetry]]
*   **Mechanism:** Measures the rate of oxygen consumption ($O_2$) and the rate of carbon dioxide production ($CO_2$). Because more than 95% of the energy expended by the body is derived from the reaction of oxygen with various macronutrients, $O_2$ consumption is a highly reliable proxy for metabolic rate.
*   **The Energy Equivalent of Oxygen:** On average, for every liter of oxygen consumed, the body liberates approximately **4.825 Calories** (kcal) of energy. 
*   **Normal Resting Value:** In a resting adult, normal oxygen consumption is approximately **250 mL/min**.

---

### The Respiratory Quotient (RQ)

During indirect calorimetry, it is crucial to understand which macronutrients the body is primarily utilizing for energy. This is determined by calculating the [[Respiratory Exchange Ratio]], which, over a period of an hour or more, perfectly equals the Respiratory Quotient (RQ).

**Formula:** 
RQ = Rate of $CO_2$ output / Rate of $O_2$ uptake

| Substrate Being Metabolized | Respiratory Quotient (RQ) | Physiological Significance |
| :--- | :--- | :--- |
| **Carbohydrates** | 1.0 | When utilizing 100% carbohydrates, the volume of $CO_2$ produced exactly matches the $O_2$ consumed. |
| **Fats** | 0.70 | Fats require more oxygen to be fully oxidized compared to the amount of $CO_2$ they produce. |
| **Proteins** | ~0.80 | Protein metabolism has an intermediate RQ, but involves measuring nitrogen excretion for exact calculations. |
| **Mixed Diet** | ~0.82 - 0.85 | A standard human diet typically produces an RQ reflecting a blend of carbohydrate and fat metabolism. |

*Clinical Note:* If an individual shifts from an RQ of 0.85 to 0.70, it indicates that their body has depleted its glycogen stores and is now metabolizing mostly fats (e.g., during starvation or prolonged fasting).

---

### Basal Metabolic Rate (BMR)

The Basal Metabolic Rate measures the minimum level of energy required to sustain vital functions (e.g., heart pumping, brain function, liver metabolism, and cell membrane potentials) while in an awake, completely rested, and fasting state.

#### Factors Affecting the BMR

*   **[[Thyroid Hormones]] (T3 and T4):** 
    *   The most profound regulators of BMR. 
    *   *Hyperthyroidism:* Can increase BMR to **+60% to +100%** above normal (resting $O_2$ consumption can jump from 250 mL/min to 400 mL/min).
    *   *Hypothyroidism:* Complete lack of thyroid secretion drops BMR to **-40% to -50%** below normal.
*   **[[Catecholamines]] (Epinephrine and Norepinephrine):** 
    *   Provide a strong calorigenic effect.
    *   Epinephrine increases BMR by **10% to 15%** by stimulating widespread cellular metabolism, non-shivering thermogenesis, and rapid breakdown of glycogen and fats via $\beta_2$ receptors.
*   **Age and Growth:** BMR is highest in growing children and gradually declines with age as lean muscle mass decreases.
*   **Sleep:** BMR falls by approximately 10% to 15% during sleep due to a drop in muscle tone and decreased sympathetic nervous system activity.

> **Mnemonic for Factors Increasing BMR:**
> **"CATCH"** the heat!
> **C**atecholamines (Epinephrine/Norepinephrine)
> **A**ctivity / Androgens (Testosterone increases muscle mass/BMR)
> **T**hyroid Hormones (T3/T4)
> **C**onsumption of food (Thermogenic effect)
> **H**eat (Fever drastically increases chemical reaction rates)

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
