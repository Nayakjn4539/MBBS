---
status: pending
tags: []
subject: Physiology
topic: Respiration In Abnormal Conditions And Abnormal Respirations
up: 592
---

# Biots Respiration

**Definition:**
Biot's respiration is a highly specific abnormal breathing pattern characterized by clusters of 3 to 4 cycles of normal or deep respiration followed by the abrupt onset of apnea (complete cessation of breathing). After the apneic pause, the breathing cycle abruptly resumes. 

> [!warning] Diagram Alert
> spirogram tracing showing 3 to 4 cycles of regular or deep breaths followed abruptly by a flat line indicating apnea, then repeating the pattern

**Key Characteristics:**
*   **Irregularity:** The cycle lacks the rhythmic predictability seen in normal breathing.
*   **Abrupt Transitions:** Both the initiation of hyperpnea (or normal breathing) and the transition into apnea occur very suddenly.
*   **Presence of Gasps:** Just before the apneic phase begins, the patient may exhibit distinct, deep gasps.
*   **Lack of Crescendo-Decrescendo:** Unlike [[Cheyne-Stokes respiration]], the tidal volume does not gradually wax and wane; the breaths during the active phase are roughly equal in depth.

**Etiology and Causes:**
Biot's respiration almost universally indicates severe neurological compromise, typically involving the respiratory centers located within the brainstem. Specific causes include:
*   **[[Acute Bacterial Meningitis|Meningitis]]**: Severe inflammation of the meninges that irritates or compresses the brainstem.
*   **Medullary lesions**: Any localized disease, trauma, or ischemia directly damaging the medulla oblongata.
*   **Increased Intracranial Pressure**: Highly elevated intracranial tension (due to brain tumors, intracranial hemorrhage, or [[cerebral edema]]) that compresses the medulla.
*   **Morphine poisoning**: Severe opioid toxicity causing profound depression of the [[medullary respiratory centers]]. 
*   **General Brainstem damage**: Any significant trauma affecting the pontomedullary junction.

> **Mnemonic for Causes of Biot's Respiration:**
> Remember the acronym **MIMM** to recall the major insults to the respiratory centers:
> *   **M** - **Meningitis**
> *   **I** - **Increased Intracranial Pressure**
> *   **M** - **Morphine poisoning**
> *   **M** - **Medullary damage**

**Comparison of Abnormal Breathing Patterns**
To ensure exam readiness, it is crucial to differentiate Biot's respiration from other frequently tested respiratory abnormalities.

| Breathing Pattern | Key Identifying Features | Primary Clinical Associations |
| :--- | :--- | :--- |
| **Biot's Respiration** | Abrupt clusters of 3-4 normal or deep breaths followed by sudden apnea. | Medullary lesions, Meningitis, Morphine poisoning, elevated Intracranial Pressure. |
| **Cheyne-Stokes Respiration** | Gradual waxing (increasing depth) and waning (decreasing depth) of breathing, leading into apnea. | Congestive heart failure, [[uremia]], severe brain disease. |
| **[[Kussmaul Breathing]]** | Continuously deep, rapid, and labored breathing ("air hunger") with **no** apnea. | [[Diabetic ketoacidosis]], severe [[metabolic acidosis]]. |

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
