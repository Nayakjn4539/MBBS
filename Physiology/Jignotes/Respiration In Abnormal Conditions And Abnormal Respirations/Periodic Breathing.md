---
status: pending
tags: []
subject: Physiology
topic: Respiration In Abnormal Conditions And Abnormal Respirations
up: 589
---

# Periodic Breathing

Periodic breathing is an abnormal respiratory pattern characterized by alternating cycles of apnea (cessation of breathing) and periods of active respiration. It demonstrates the interaction and occasional instability of the chemical mechanisms regulating ventilation.

#### Physiological Periodic Breathing (Post-Hyperventilation)
This pattern can be induced in a normal individual following a period of voluntary hyperventilation. 
*   **Mechanism**: 
    1.  Voluntary hyperventilation (for 2-3 minutes) blows off large amounts of carbon dioxide, causing a significant drop in arterial PCO2 and an increase in alveolar PO2.
    2.  The decreased PCO2 removes the normal hypercapnic drive for ventilation, resulting in a period of apnea.
    3.  During apnea, alveolar PO2 falls and PCO2 slowly rises.
    4.  Breathing resumes due to hypoxic stimulation of the carotid chemoreceptors and aortic chemoreceptors *before* the CO2 level has returned to normal. 
    5.  A few shallow breaths eliminate the hypoxic stimulus, and because PCO2 is still below the threshold, breathing stops again.
    6.  This cycle repeats until arterial PCO2 gradually accumulates and returns to normal, restoring the normal continuous respiratory drive.

#### Cheyne-Stokes Respiration
[[Cheyne-Stokes respiration]] is the most common clinically observed form of periodic breathing.
*   **Pattern**: A gradual waxing and waning pattern. Tidal volume and ventilatory frequency progressively increase over several breaths (hyperpnea), then progressively decrease until apnea occurs. The cycle usually repeats every 40 to 60 seconds.
*   **Pathophysiological Mechanisms**:
    *   **Prolonged Circulation Time (Slow Blood Flow)**: Seen primarily in severe cardiac failure. There is a long delay for the transport of blood from the [[Anantomical development of lungs|lungs]] to the brain. By the time the [[medullary respiratory centers]] sense a change in PCO2 and alter ventilation, the lungs have already overcompensated. This creates a delayed, overshooting/undershooting ventilatory effort.
    *   **Increased Feedback Gain (Neurological)**: Seen in patients with brain damage. Disruption of neural pathways that normally inhibit respiration leads to an increased sensitivity to carbon dioxide. The respiratory center over-responds to minute changes in PCO2, driving PCO2 below the critical apneic threshold, causing the cycle to repeat.
*   **Common Causes**:
    *   Congestive heart failure
    *   [[Uremia]]
    *   Brain damage (e.g., head trauma, increased intracranial pressure, [[Stroke and Rheumatic Heart Disease|stroke]])
    *   Normal individuals during deep sleep at high altitude

> **Mnemonic for Cheyne-Stokes Causes:** **HUBS**
> **H**eart failure
> **U**remia
> **B**rain disease/damage
> **S**leep at high altitude

> [!warning] Diagram Alert
> A graphical tracing showing lung volume over time, depicting the classic diamond-shaped waxing and waning of tidal volumes followed by flat horizontal lines representing apneic pauses in Cheyne-Stokes respiration, along with overlaid tracking curves for Alveolar PO2 and PCO2

#### Biot's Respiration (Ataxic Breathing)
Another highly abnormal respiratory pattern that must be differentiated from Cheyne-Stokes respiration.
*   **Pattern**: 3 to 4 cycles of normal, equal-depth respirations followed by an abrupt onset of apnea, lacking the gradual waxing/waning characteristic of Cheyne-Stokes. Deep gasps may occur before the apnea.
*   **Common Causes**: 
    *   [[Acute Bacterial Meningitis|Meningitis]]
    *   Morphine poisoning
    *   Increased intracranial pressure
    *   Direct damage to the medulla / brainstem

#### Comparison of Abnormal Respiratory Patterns

| Feature | Cheyne-Stokes Respiration | Biot's Respiration | [[Kussmaul Breathing]] |
| :--- | :--- | :--- | :--- |
| **Breathing Pattern** | Gradual waxing and waning of depth/rate, followed by apnea. | Abrupt irregular periods of normal breathing followed by abrupt apnea. | Deep, rapid, and continuous "air hunger" breathing without apnea. |
| **Primary Pathophysiology** | Delayed blood flow to brain or altered CO2 sensitivity. | Severe injury to medullary respiratory centers. | Severe [[metabolic acidosis]] driving maximum respiratory compensation. |
| **Classic Clinical Associations** | [[Heart failure]], brain damage, uremia. | Meningitis, medullary lesions, opiate poisoning. | [[Diabetic ketoacidosis]] (DKA). |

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
