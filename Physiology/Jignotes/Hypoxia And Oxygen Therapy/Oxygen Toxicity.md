---
status: pending
tags: []
subject: Physiology
topic: Hypoxia And Oxygen Therapy
up: 580
---
# Oxygen Toxicity

### Mechanism of Oxygen Toxicity

When oxygen is delivered at excessively high concentrations or pressures, it surpasses the body's normal defensive thresholds, leading to the excessive formation of [[Reactive Oxygen Species]] (ROS) and subsequent cellular damage.

*   **Generation of Free Radicals**: Molecular $O_2$ is converted into active forms called oxygen free radicals, primarily the Superoxide Anion ($O_2^-$) and [[Hydrogen Peroxide as Disinfectant|Hydrogen Peroxide]] ($H_2O_2$).
*   **Normal Defense Mechanisms**: Under normal physiological conditions, tissues contain protective enzymesâ€”specifically Peroxidases, Catalases, and Superoxide Dismutasesâ€”that rapidly neutralize and remove these free radicals before they can cause harm. 
*   **Pathogenesis of Toxicity**: When exposed to extreme $O_2$ tensions, the overwhelming production of ROS exhausts the enzymatic defenses. This causes severe oxidative stress, leading to the oxidation of Polyunsaturated Fatty Acids (essential components of [[Cell Membrane|cell membranes]]) and the destruction of vital cellular metabolic enzymes. 

> [!warning] Diagram Alert
> Flowchart illustrating the generation of reactive oxygen species from excessive oxygen and the subsequent cellular damage versus protective enzymatic clearance pathways

---

### Classification of Oxygen Toxicity

Oxygen toxicity generally manifests in two distinct clinical forms depending on the pressure of the oxygen administered and the duration of exposure.

#### 1. Acute Oxygen Toxicity (Nervous System Toxicity)
Acute toxicity targets the [[Central Nervous System]] (CNS) and is typically precipitated by breathing 100% $O_2$ at high pressures, such as those used in Hyperbaric Oxygen Therapy (HBO) or deep-sea diving.

*   **Susceptibility**: Nervous tissue is exceptionally vulnerable due to its uniquely high lipid content, making it highly susceptible to lipid peroxidation by free radicals.
*   **Time-Pressure Relationship**: The onset of CNS symptoms is directly proportional to the applied pressure. At 4 atmospheres (atm), symptoms can develop within 30 minutes in half of patients. At 6 atm, lethal convulsions can develop in mere minutes. 
*   **Clinical Features**:
    *   Muscle twitching
    *   [[Tinnitus]] (ringing in the ears)
    *   Dizziness
    *   [[Seizures|Convulsions]]
    *   [[Coma]] (can be rapidly fatal if not immediately addressed).

> **Mnemonic for Acute CNS Toxicity:**
> **M**uscles **T**witch **D**uring **C**ritical **C**onditions:
> **M**uscle twitching
> **T**innitus
> **D**izziness
> **C**onvulsions
> **C**oma

#### 2. Chronic Oxygen Toxicity (Pulmonary Disability)
Chronic toxicity predominantly affects the respiratory system. It occurs when a patient is exposed to 80-100% $O_2$ at 1 atm (normobaric pressure) for extended periods (usually > 8 to 12 hours).

*   **Susceptibility**: The air spaces of the lungs are directly exposed to the high $O_2$ pressure of inhaled gas. In contrast, other body tissues are protected because the Hemoglobin-Oxygen Buffer System safely regulates and steps down the tissue $PO_2$ to normal levels.
*   **Early Clinical Features** (8+ hours):
    *   Irritation of respiratory passages
    *   Substernal distress
    *   Nasal congestion
    *   Sore throat
    *   Coughing
*   **Late Clinical Features** (12+ hours):
    *   Damage to the linings of the bronchi and alveoli
    *   Lung passageway congestion
    *   [[Hemodynamic Pulmonary Edema|Pulmonary edema]]
    *   [[Atelectasis]]

---

### Comparison of Acute and Chronic Oxygen Toxicity

| Feature | Acute (CNS) Toxicity | Chronic (Pulmonary) Toxicity |
| :--- | :--- | :--- |
| **Primary Target** | Central Nervous System | [[Examination of the Newborn#Respiratory System\|Respiratory System]] |
| **Triggering Condition** | High pressure $O_2$ (> 1 atm), e.g., hyperbaric chambers | 80-100% $O_2$ at 1 atm (normobaric) |
| **Timeframe of Onset** | Minutes to < 1 hour (depending on exact atm) | 8 to 12+ hours |
| **Pathological Basis** | Lipid peroxidation of lipid-rich nervous tissue | Direct exposure of alveolar/bronchial lining bypassing the Hemoglobin-Oxygen Buffer System |
| **Key Symptoms** | Muscle twitching, tinnitus, dizziness, convulsions, coma | Substernal distress, coughing, pulmonary edema, atelectasis |

---

### Safe Administration of [[Oxygen Therapy]]

While high-pressure oxygen carries risks of toxicity, Hyperbaric Oxygen Therapy remains extremely valuable for conditions like [[Carbon Monoxide Poisoning]], [[Decompression Sickness]], [[Air Embolism]], and [[Clostridium Perfringens#Gas Gangrene|Gas Gangrene]]. 
*   **Safe Parameters**: To prevent $O_2$ toxicity, hyperbaric oxygen exposures are carefully regulated. Exposures to 100% $O_2$ at 2 to 3 atm are generally safe and prevent acute toxicity provided the exposure duration is strictly limited to 5 hours or less.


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
