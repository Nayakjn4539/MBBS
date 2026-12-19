---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 148
---

# Metabolic Properties of Cardiac Muscle

### Structural Adaptations for Cardiac Metabolism
Cardiac muscle is highly specialized to work continuously without fatigue for a lifetime. To sustain this constant mechanical work, it has distinct structural and metabolic adaptations ensuring a steady supply of [[adenosine triphosphate]] (ATP):
*   **Abundant Mitochondria:** Up to 30% of the volume of a cardiac muscle cell is occupied by [[mitochondria]], containing the enzymes necessary for [[Oxidative Phosphorylation|oxidative phosphorylation]].
*   **Rich Capillary Network:** Ensures a continuous and rapid delivery of oxygen and nutrients.
*   **High Myoglobin Content:** Contains a large amount of [[myoglobin]], a muscle pigment that binds oxygen and functions as an intracellular oxygen storage mechanism, giving the heart its characteristic red color.

> [!warning] Diagram Alert
> diagram showing the ultrastructure of a cardiomyocyte highlighting the high density of mitochondria sandwiched between myofibrils, and a rich adjacent capillary network

### Primary Pathways of ATP Production
The myocardium functions almost exclusively aerobically. 
1.  **Oxidative Phosphorylation:** Under normal conditions, >98% of ATP resynthesis occurs via oxidative phosphorylation within the mitochondria. 
2.  **Anaerobic Glycolysis:** Under basal conditions, less than 1% to 2% of the total energy liberated is provided by [[anaerobic glycolysis]].

### Substrate Utilization
Cardiac muscle is metabolically flexible, meaning it preferentially utilizes substrates that are available in the largest concentration in the arterial blood.

*   **Free Fatty Acids:** Under resting/basal conditions, the primary energy source is the oxidation of [[fatty acids]], which supply approximately **60% to 70%** of the heart's caloric needs.
*   **Carbohydrates:** Carbohydrates ([[glucose]] and lactate) supply roughly **25% to 35%** of the energy. During heavy exercise, the heart efficiently extracts and oxidizes circulating lactate produced by actively contracting skeletal muscle.
*   **Ketones and Amino Acids:** These account for the remaining **5% to 10%**. However, [[ketone bodies]] (especially acetoacetate) are readily oxidized by the heart and become a major energy source during states of starvation or [[diabetic ketoacidosis]].

**Mnemonic to remember cardiac substrates:** 
**FLAG-K** (The heart flies its metabolic **FLAG-K**)
*   **F**atty acids (Primary at rest)
*   **L**actate (Used heavily during exercise)
*   **A**mino acids (Minor contribution)
*   **G**lucose (Increases after meals)
*   **K**etones (Major during starvation/diabetic acidosis)

#### Substrate Preference Based on Physiological States

| Physiological State | Primary Substrate Utilized | Metabolic Shift / Characteristics |
| :--- | :--- | :--- |
| **Fasting / Basal State** | Fatty acids | High baseline reliance on β-oxidation of fats. |
| **Postprandial (After meals)** | Glucose | Increased blood glucose drives a temporary shift toward carbohydrate utilization. |
| **Heavy Exercise** | Lactate | The heart extracts and oxidizes excess lactate released into circulation by skeletal muscles. |
| **Starvation / Diabetic Acidosis** | Ketone bodies | Massive utilization of acetoacetate and β-hydroxybutyrate as alternative fuels. |

### Oxygen Consumption and Cardiac Work
*   **Matching Demand:** The rate of oxygen consumption by the heart is an excellent and direct measure of the chemical energy liberated to perform the work of contraction. As cardiac work increases (e.g., increased heart rate or stroke volume), oxygen utilization for oxidative phosphorylation increases proportionally.
*   **Metabolic Vasodilation:** Increased myocardial metabolism rapidly decreases coronary arterial resistance via the release of vasodilator metabolites (like [[adenosine]], $CO_2$, $H^+$, and $K^+$), ensuring oxygen supply meets the heightened demand.

### Metabolism During Ischemia and Hypoxia
*   **Shift to Anaerobic Metabolism:** During myocardial ischemia or severe [[hypoxia]], oxygen delivery is compromised. The heart is forced to rely on anaerobic glycolysis for energy.
*   **Consequences of Ischemia:** 
    *   Anaerobic metabolism can only increase to supply about 10% of needed energy, which is vastly inadequate to sustain continuous ventricular contractions.
    *   The process rapidly depletes blood glucose and intracellular glycogen stores.
    *   It leads to the massive accumulation of [[Lactic Acid Formation|lactic acid]], causing severe intracellular acidosis.
    *   This combination of ATP depletion and cellular acidosis severely depresses myocardial contractility and can lead to cell death ([[Myocardial Infarction)|myocardial infarction]]) if perfusion is not restored.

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
