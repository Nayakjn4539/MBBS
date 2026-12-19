---
status: pending
tags: []
subject: Obstetrics
topic: The Term Newborn Infant
up: 223
---

# Apgar Score

### **Apgar Score in the Term Newborn**

**Overview and Purpose**
The Apgar score was introduced by Dr. Virginia Apgar in 1953 to standardize the evaluation of a newborn's clinical status immediately after birth. It provides a rapid, semi-quantitative assessment of the infant's oxygenation status and adaptation to the extrauterine environment.
*   **1-minute score:** Measures how well the newborn tolerated the processes of labor and [[Pregnancy and Delivery#Delivery|delivery]].
*   **5-minute score:** Assesses how well the newborn is adapting to extrauterine life.
*   **Extended scoring:** If the score remains significantly depressed at 5 minutes, it should be evaluated again at 5-minute intervals (e.g., at 10, 15, and 20 minutes) to assess the effectiveness of neonatal resuscitation efforts.

> [!warning] Diagram Alert
> flowchart showing the timeline of Apgar score assessment at 1, 5, 10, 15, and 20 minutes post-delivery alongside corresponding resuscitation steps

**Components of the Apgar Score**
The score is calculated by evaluating five easily identifiable clinical signs. Each sign is assigned a value of 0, 1, or 2, with the total score ranging from 0 to 10. 

*Mnemonic to remember the components:* **APGAR**
*   **A** - Appearance (Skin color)
*   **P** - Pulse (Heart rate)
*   **G** - Grimace (Reflex irritability)
*   **A** - Activity (Muscle tone)
*   **R** - Respiration (Respiratory effort)

| Clinical Sign | 0 Points | 1 Point | 2 Points |
| :--- | :--- | :--- | :--- |
| **Heart rate (Pulse)** | Absent | < 100 beats per minute | ≥ 100 beats per minute |
| **Respiratory effort** | Absent / Apneic | Slow, irregular | Good, vigorous crying |
| **[[Muscle tone]] (Activity)** | Flaccid | Some flexion of extremities | Active body movements |
| **Reflex irritability (Grimace)** | No response | Grimace | Vigorous cry, cough, or sneeze |
| **Color (Appearance)** | Blue, pale | Body pink, extremities blue (acrocyanosis) | Completely pink |
**Interpretation and Clinical Management**
The total score classifies the newborn's condition and dictates the immediate level of intervention required:
*   **Score 7–10 (No depression / Normal):** The baby is pink, breathing regularly, and has a heart rate over 100 bpm.
    *   *Management:* Clear the [[oropharynx]] and [[nasopharynx]] of mucus using gentle suction, dry the infant, place under a radiant heat source, and hand the infant to the mother if the 5-minute assessment remains normal. [[Oxygen therapy]] is only administered if explicitly required.
*   **Score 4–6 (Mild depression):** The baby requires some assistance in transitioning.
    *   *Management:* Usually responds to tactile stimulation and positive-pressure ventilation with oxygen via a bag and mask device. 
*   **Score 0–3 (Severe depression / Critically low):** The baby is severely compromised.
    *   *Management:* Requires prompt, active neonatal resuscitation, which may include [[endotracheal intubation]], [[chest compressions]], and medications like [[epinephrine]] or volume expanders depending on the clinical progression.

**Limitations and Prognostic Significance**
While the Apgar score is universally utilized, it has distinct clinical limitations that must be recognized to prevent misinterpretation:
*   **Not a standalone diagnostic tool:** An isolated low score should *not* be used as the sole measure to diagnose birth asphyxia or to assume that neurological damage occurred during the birthing process. 
*   **Confounding factors:** Several factors completely unrelated to fetal hypoxia can artificially lower the score. These include:
    *   **Prematurity:** A healthy preterm infant may receive a low score strictly due to physiological immaturity (e.g., naturally lower muscle tone and respiratory effort).
    *   **Maternal medications:** Narcotics or general anesthetics administered to the mother can cross the placenta and cause neonatal depression.
    *   **Other conditions:** Fetal congenital malformations, perinatal infections, and neurological syndromes.
*   **Predicting Long-term Outcomes:** A 5-minute Apgar score of 3 or less correlates poorly with adverse long-term neurological outcomes. However, if the score remains 0–3 at **20 minutes of age**, it is associated with a significantly increased risk of major neurological sequelae (such as hypoxic-ischemic encephalopathy) and neonatal mortality.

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
