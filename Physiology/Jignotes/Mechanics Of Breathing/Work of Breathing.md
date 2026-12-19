---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 538
---

# Work of Breathing

### Definition and Physical Principles

The work of breathing refers to the energy expended by the [[respiratory muscles]] (primarily the diaphragm and intercostal muscles) to expand the thoracic cavity, inflate the [[Anantomical development of lungs|lungs]], and overcome resistance during the respiratory cycle. 

Physiologically, mechanical work is defined as the product of pressure and volume:
**Work (W) = Pressure (P) Ã— Î” Volume (Î”V)**
*   **P** represents the transpulmonary pressure (the force required to generate airflow and overcome tissue recoil).
*   **Î”V** represents the change in lung volume.

> [!warning] Diagram Alert
> Pressure-volume curve demonstrating the work of breathing, highlighting areas representing elastic and flow-resistive work during inspiration and expiration

### Components of Respiratory Work

The total mechanical workload of breathing is divided into two major functional categories that the respiratory muscles must overcome:

1.  **Elastic Work (Compliance Work):**
    *   Work required to expand the lungs against the elastic recoil of the lung parenchyma and the chest wall.
    *   In a normal physiological state, this makes up the majority of the work during a quiet [[inspiration]].
    *   Because [[expiration]] is normally passive at rest, the potential energy stored in the expanded elastic tissues during inspiration drives the expiratory phase.
2.  **Non-elastic Work (Flow-Resistive Work):**
    *   **[[Airway Resistance]] Work:** The energy required to overcome the frictional resistance of air flowing through the branching [[tracheobronchial tree]].
    *   **Tissue Resistance Work:** The energy required to overcome the viscous resistance of the lung tissues and chest wall sliding past one another during expansion and contraction.

### Energy Expenditure 

*   **Resting State:** In healthy individuals, the work of breathing consumes only about **5% of the total body [[Nonexercise Activity Thermogenesis|energy expenditure]]**.
*   **During Exercise:** Total energy expenditure for breathing increases significantly to match the higher minute ventilation requirements. 
*   **In Disease States:** Alterations in the mechanical properties of the lung or chest wall drastically increase the metabolic cost of breathing, predisposing the patient to respiratory muscle fatigue.

### Optimization of Breathing Patterns

The [[central nervous system]] automatically adjusts the respiratory rate and tidal volume to minimize the work of breathing depending on the underlying mechanical constraints of the lungs. 

| Disease Category | Primary Pathology | Major Work Component Increased | Adaptive Breathing Pattern |
| :--- | :--- | :--- | :--- |
| **Obstructive lung disease** (e.g., [[asthma]], [[Chronic Bronchitis\|COPD]]) | Increased airway resistance | Non-elastic work (Flow-resistive work) | **Slow and deep** (low frequency) |
| **Restrictive lung disease** (e.g., pulmonary fibrosis) | Decreased [[lung compliance]] (increased stiffness) | Elastic work | **Rapid and shallow** (high frequency) |

> **Mnemonic for Adaptive Breathing:**
> * **O**wls **S**leep **D**eeply: **O**bstructive = **S**low & **D**eep 
> * **R**abbits **R**un **S**hallow: **R**estrictive = **R**apid & **S**hallow

### Clinical Significance

*   **Respiratory Muscle Fatigue:** When the work of breathing exceeds the energy supply or endurance capacity of the respiratory muscles, fatigue sets in. 
*   **Respiratory Failure:** Respiratory muscle fatigue is the most common physiological cause of respiratory failure, defined as the inability to maintain adequate gas exchange to meet the body's metabolic demands.
*   **Mechanical Ventilation:** In critical settings where the work of breathing is unsustainably high, artificial [[positive pressure ventilation]] is used to offload the burden from the respiratory muscles, preventing exhaustion and hypoxemia.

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
