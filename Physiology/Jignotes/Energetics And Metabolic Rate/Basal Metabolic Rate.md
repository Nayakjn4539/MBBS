---
status: pending
tags: []
subject: Physiology
topic: Energetics And Metabolic Rate
up: 775
---

# Basal Metabolic Rate

### Definition and Core Concepts

Basal Metabolic Rate (BMR) represents the minimum amount of energy required to maintain the body's essential and vital metabolic functions in a waking state. It accounts for approximately 60% to 70% of the total daily [[Work of Breathing#Energy Expenditure|Energy Expenditure]] in a normal, resting adult. 

The energy generated is utilized for:
*   Maintaining the [[Resting Membrane Potential]] of all cells (primarily via the [[Na+-K+ ATPase]] pump).
*   Essential continuous work by vital organs (cardiac pumping, respiratory muscle contraction, renal filtration, and CNS function).
*   Synthesis and breakdown of intracellular molecules and organelles.
*   Maintenance of basic Body Temperature.

> [!warning] Diagram Alert
> pie chart illustrating the components of total daily energy expenditure showing bmr as 60 to 70 percent physical activity as 25 to 30 percent and thermogenic effect of food as 10 percent

### Components of Total Energy Output
Total energy output in the human body is partitioned into several measurable physiological components:
1.  **Basal Metabolic Functions:** Energy consumed to maintain baseline cellular and organ viability (Basal Metabolic Rate).
2.  **Muscle Activity:** Energy consumed during physical activity, including involuntary shivering.
3.  **Diet-Induced Thermogenesis:** Energy required for digesting, absorbing, and processing food (the [[Thermogenic Effect of Food]] or Specific Dynamic Action).
4.  **Temperature Regulation:** Energy utilized in adaptive thermogenesis to maintain Body Temperature against environmental extremes.

---

### Standard Conditions for Measuring BMR

Because physical activity, eating, and environmental temperature drastically alter metabolism, BMR must be measured under strictly controlled physiological conditions. 

**Mnemonic for BMR Measurement Conditions:** **FARM**
*   **F**asting: Post-absorptive state (12 to 14 hours after the last meal) to eliminate the Thermogenic Effect of Food.
*   **A**wake: The subject must not be sleeping (sleep decreases metabolic rate).
*   **R**esting: Complete physical rest (supine position for at least 30 minutes prior to the test).
*   **M**entally and Physically Relaxed: To prevent the release of [[Epinephrine]] and [[Norepinephrine]] from sympathetic activation. Conducted in a thermoneutral environment (comfortable room temperature).

---

### Factors Influencing Basal Metabolic Rate

BMR varies widely among individuals and is continuously adjusted by the body's control systems in response to physiological demands.

#### 1. Hormonal Regulation
*   **Thyroid Hormones ([[Thyroxine]] and [[Triiodothyronine]]):** The primary and most potent regulators of BMR. They increase Oxygen Consumption and metabolic rate in almost all body tissues.
    *   *Pathological variations:* In [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]], BMR can increase to **+60% to +100%** (or +80%) above normal. In [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]], BMR drops to **-40% to -50%** below normal.
    *   *High-Yield Exception:* T3/T4 increase Oxygen Consumption in all tissues **EXCEPT** the Anterior Pituitary, adult Brain, Gonads (testes and ovaries), [[Uterus]], [[Lymph Nodes]], and [[Spleen]].
*   **Catecholamines:** Epinephrine and Norepinephrine secreted by the [[Adrenal Medulla]] and the Sympathetic Nervous System directly stimulate cellular metabolism and glycogenolysis, raising BMR.
*   **Other Hormones:** [[Growth Hormone]] and [[Testosterone]] exert anabolic effects that increase cellular mass and protein synthesis, resulting in an overall increase of BMR (by 10-15%). 

#### 2. Physiological and Environmental Factors
*   **Muscle Mass and Body Surface Area:** Greater skeletal muscle mass requires more baseline energy. BMR is directly proportional to body surface area.
*   **Age and Sex:** BMR is highest in rapidly growing infants and children. It gradually declines with age as muscle mass decreases and adipose tissue increases. Males generally have a higher BMR than females due to a higher percentage of lean muscle mass (driven by Testosterone).
*   **Body Temperature (Fever):** Chemical reactions are temperature-dependent. An increase in cellular temperature significantly increases metabolic chemical activity. A 1°C increase in Body Temperature increases the BMR by approximately 10-13%.
*   **Climate:** Individuals living in consistently cold climates undergo cold acclimatization, developing a higher baseline BMR due to increased thyroid hormone secretion to enhance heat production. 

---

### Comparison of Factors Altering BMR

| Factor | Causes INCREASE in BMR | Causes DECREASE in BMR |
| :--- | :--- | :--- |
| **Thyroid Status** | Hyperthyroidism | Hypothyroidism |
| **Nervous System** | High Sympathetic Stimulation / Stress | Sympathetic blockade / Relaxation |
| **Age** | Infancy, Childhood, Puberty | Advanced Age (Elderly) |
| **Sex** | Male (higher lean muscle mass) | Female (higher adipose percentage) |
| **Body Temperature**| Fever, Infection | Hypothermia |
| **Nutritional Status**| Overfeeding, Post-prandial state | Starvation, Malnutrition, Fasting |
| **Environmental** | Cold climate adaptation | Tropical/Hot climate adaptation |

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
