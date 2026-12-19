---
status: pending
tags: []
subject: Physiology
topic: Respiration In Abnormal Conditions And Abnormal Respirations
up: 590
---

# Cheyne-Stokes Respiration

### Definition and Characteristics

Cheyne-Stokes respiration is a distinct form of [[periodic breathing]] characterized by a highly irregular, cyclical pattern of ventilation. 

The pattern manifests with the following sequence:
1. **Waxing Phase:** A progressive, step-by-step increase in both tidal volume and ventilatory frequency (hyperpnea/hyperventilation).
2. **Waning Phase:** A gradual decrease in the depth and rate of respiration.
3. **Apneic Phase:** A temporary cessation of breathing (apnea) that interrupts the cycle before the waxing phase begins again.

> [!warning] Diagram Alert
> Line graph depicting the respiratory pattern of Cheyne-Stokes respiration, showing a spindle-shaped waxing and waning curve of tidal volume separated by flat lines indicating periods of apnea

### Pathophysiology 

The mechanism underlying Cheyne-Stokes respiration involves a dysfunctional feedback loop between the lungs, the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]], and the respiratory center in the brain. The two primary drivers of this condition are:

*   **Circulatory Delay (Phase Lag):** In conditions with poor cardiac output (e.g., [[Heart failure|congestive heart failure]]), there is remarkably slow cerebral blood flow. As a result, changes in arterial PCO2 within the pulmonary blood occur far in advance of the PCO2 changes detected by the respiratory neurons in the brain. This overshooting and undershooting creates a delayed feedback loop, causing the depth of respiration to correspond with the delayed brain PCO2 rather than the real-time pulmonary blood PCO2.
*   **Increased CO2 Sensitivity:** Some patients exhibit a hypersensitive respiratory center, often due to the disruption of specific [[Semicircular Canals 1#Neural Pathways|neural pathways]] that normally exert an inhibitory effect on respiration. The heightened sensitivity to carbon dioxide causes the patient to over-respond, triggering a relative hyperventilation. This blows off excess carbon dioxide, lowering the arterial PCO2 and inducing a period of apnea. During the apneic episode, carbon dioxide re-accumulates until the threshold is crossed, triggering another exaggerated cycle of hyperventilation.

### Etiology (Causes)

Cheyne-Stokes respiration can be observed in both physiological and pathological states:

**Pathological Causes:**
*   **Congestive heart failure:** The most common cause, due to prolonged circulation time delaying gas exchange feedback to the brainstem.
*   **Brain diseases and Neurological Insults:** Includes head trauma, increased intracranial pressure, and structural lesions. For example, as a mass expands and causes uncal herniation into the midbrain, this characteristic waxing-and-waning pattern often develops.
*   **[[Uremia]]:** A severe complication of [[Acute renal failure|kidney failure]] that leads to metabolic encephalopathy.

**Physiological Causes:**
*   **Deep Sleep:** It occasionally occurs in completely normal individuals during deep sleep.
*   **High altitude:** Can be observed in healthy individuals sleeping at high elevations due to the competing drives of [[hypoxia]] and [[hypocapnia]].

### Differential Diagnosis of Abnormal Breathing Patterns

To perform well on exams, it is crucial to distinguish Cheyne-Stokes respiration from other characteristic forms of abnormal respirations. 

| Breathing Pattern | Key Characteristics | Classic Clinical Associations |
| :--- | :--- | :--- |
| **Cheyne-Stokes respiration** | Waxing and waning tidal volume interspersed with periods of apnea. | Congestive heart failure, increased intracranial pressure, uremia, uncal herniation. |
| **Biot's respiration** | 3 to 4 cycles of normal, equal-depth respiration followed by an abrupt onset of apnea. | [[Acute Bacterial Meningitis\|Meningitis]], morphine poisoning, severe damage to the medulla. |
| **[[Kussmaul breathing]]** | Deep, rapid, and labored breathing ("air hunger") without apneic pauses. | [[Diabetic ketoacidosis]] (driven by excess [[Chemical acid-base buffer systems\|hydrogen ions]] stimulating the respiratory center). |

### Mnemonic for Cheyne-Stokes Causes

To remember the primary triggers for Cheyne-Stokes respiration, remember the acronym **C-H-E-Y-N-E**:
*   **C** - Congestive heart failure
*   **H** - Head trauma / High altitude (during sleep)
*   **E** - Encephalopathy (e.g., uremia)
*   **Y** - Yawning / Deep sleep (Physiological)
*   **N** - Neurological lesions (increased intracranial pressure, uncal herniation)
*   **E** - Extra sensitive to carbon dioxide (Pathophysiological mechanism)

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
