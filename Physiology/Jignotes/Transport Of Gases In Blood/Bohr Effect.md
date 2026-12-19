---
status: pending
tags: []
subject: Physiology
topic: Transport Of Gases In Blood
up: 552
---

# Bohr Effect

The Bohr effect describes the physiological phenomenon where a decrease in [[Acid Base Equillibrium|blood pH]] (increased hydrogen ion concentration) or an increase in the partial pressure of carbon dioxide ($pCO_2$) decreases the affinity of [[hemoglobin]] for oxygen. This facilitates the unloading of oxygen from hemoglobin in metabolically active tissues.

#### Mechanism of Action
The mechanism is driven by the production of metabolic waste products in active tissues:
1. **$CO_2$ Production:** Metabolizing tissues produce carbon dioxide ($CO_2$), which diffuses into the [[blood]] and enters red blood cells ([[Red Cells|erythrocytes]]).
2. **Hydration Reaction:** Inside the red blood cell, the enzyme carbonic anhydrase catalyzes the reaction of $CO_2$ with water ($H_2O$) to form carbonic acid ($H_2CO_3$).
3. **Dissociation:** Carbonic acid rapidly dissociates into bicarbonate ions ($HCO_3^-$) and [[Chemical acid-base buffer systems|hydrogen ions]] ($H^+$).
4. **Hemoglobin Protonation:** The generated $H^+$ binds to specific amino acid residues (like [[histidine]]) on the hemoglobin molecule. 
5. **Conformational Change:** This protonation stabilizes the **T-state (tense state)** of hemoglobin, which has a lower affinity for oxygen, promoting the release of $O_2$ to the tissues.
6. **Carbaminohemoglobin Formation:** $CO_2$ also directly binds to the terminal amino groups of the hemoglobin chains to form carbaminohemoglobin, which further stabilizes the T-state and assists in oxygen unloading.

#### Oxygen-Hemoglobin Dissociation Curve
The Bohr effect manifests graphically as a **rightward shift** of the oxygen-hemoglobin dissociation curve. This right shift indicates that at any given partial pressure of oxygen ($pO_2$), the oxygen saturation of hemoglobin is lower, meaning more oxygen is unloaded into the tissues.

> [!warning] Diagram Alert
> A graph showing the Oxygen-Hemoglobin Dissociation Curve with a normal sigmoidal curve in the center, a right-shifted curve indicating the Bohr effect (low pH, high CO2, high temperature, high 2,3-DPG), and a left-shifted curve (high pH, low CO2, low temperature, low 2,3-DPG).

**Factors Influencing the Oxygen-Hemoglobin Dissociation Curve**

| Variable | Right Shift (Decreased $O_2$ Affinity) | Left Shift (Increased $O_2$ Affinity) |
| :--- | :--- | :--- |
| **pH** | Decreased ([[acidosis]]) | Increased ([[alkalosis]]) |
| **$pCO_2$** | Increased ([[hypercapnia]]) | Decreased ([[hypocapnia]]) |
| **Temperature** | Increased (e.g., [[fever]], [[Glycogenesis\|exercise]]) | Decreased |
| **[[Oxygen Transport in Blood\|2,3-DPG]] (or 2,3-BPG)** | Increased (e.g., high altitude, [[Definition and Classification of Anemia\|anemia]])| Decreased (e.g., stored blood) |
| **Hemoglobin type** | Adult hemoglobin ($HbA$) | Fetal hemoglobin ($HbF$), [[Carbon monoxide]] poisoning |

> **Mnemonic for Rightward Shift:**
> **"CADET, face Right!"**
> **C** = Carbon dioxide increased
> **A** = Acidosis (decreased pH)
> **D** = 2,3-DPG increased
> **E** = Exercise
> **T** = Temperature increased

#### Physiological Significance
* **Metabolically Active Tissues:** During exercise or high metabolic activity, tissues consume more $O_2$ and produce more $CO_2$, $H^+$, and heat. The Bohr effect ensures that hemoglobin senses this local environment and automatically unloads extra oxygen exactly where it is needed most.
* **Pulmonary Capillaries:** In the [[Anantomical development of lungs|lungs]], the reverse occurs. As $CO_2$ diffuses out of the blood into the [[alveoli]], blood pH slightly rises (becomes more alkaline). This shifts the dissociation curve back to the left, increasing hemoglobin's affinity for $O_2$ and maximizing oxygen uptake.

#### Double Bohr Effect (Fetal-Maternal Gas Exchange)
The Double Bohr effect is a crucial mechanism operating within the placenta that facilitates highly efficient bidirectional gas exchange between the mother and the fetus:
1. **Maternal Side:** Fetal blood entering the placenta carries a large amount of $CO_2$. This $CO_2$ diffuses into the maternal blood. The addition of $CO_2$ makes the maternal blood more acidic, causing a **right shift** (Bohr effect), which forces maternal hemoglobin to release $O_2$.
2. **Fetal Side:** Simultaneously, the loss of $CO_2$ from the fetal blood makes it more alkaline. This causes a **left shift** in the fetal oxygen-hemoglobin dissociation curve, increasing the affinity of fetal hemoglobin ($HbF$) for $O_2$, allowing it to efficiently snatch up the $O_2$ just released by the mother.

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
