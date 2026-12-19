---
status: pending
tags: []
subject: Pediatrics
topic: Developmental And Behavioural Disorders
up: 31
---

# Parasomnias

### Definition
Parasomnias are defined as abnormal behavioral and/or motor manifestations that occur during sleep. These episodes can sometimes mimic epileptic seizures but are generally benign, non-epileptic events.

### Classification
Parasomnias are classified based on the phase of the [[sleep cycle]] in which they predominantly occur: Non-rapid eye movement (NREM) stage and Rapid eye movement (REM) stage.

#### 1. NREM Parasomnias
*   **Timing:** Predominantly seen during the **first half of sleep**.
*   **Frequency:** These are the more common types of parasomnias in children.
*   **Memory:** The child typically has **no recall** of the event the next day.
*   **Major Types:**
    *   **Sleep walking ([[Somnambulism]]):** The child is awake and ambulatory (walking around) but remains in a state of altered consciousness. 
    *   **Confusional arousals:** The child is awake but not ambulatory, often appearing disoriented.
    *   **Sleep terrors (Night terrors):** Characterized by sudden arousals where the child appears heavily disturbed, disorientated, and confused. The child is typically inconsolable and may let out a spine-chilling scream. They have no memory of the event the next morning.

#### 2. REM Parasomnias
*   **Timing:** Predominantly seen during the **second half of sleep**.
*   **Frequency:** Relatively uncommon compared to NREM parasomnias.
*   **Memory:** The child is highly likely to remember the event upon waking up.
*   **Major Types:**
    *   **Nightmares:** Unpleasant or bad dreams that may be accompanied by bizarre movements and behavioral manifestations. The child wakes up fully and may remain frightened the next day.

> [!warning] Diagram Alert
> Table or flowchart comparing the onset, recall, and common types of NREM versus REM parasomnias

### Clinical Differentiation: NREM vs. REM Parasomnias

| Feature | NREM Parasomnias | REM Parasomnias |
| :--- | :--- | :--- |
| **Timing during sleep** | First half of the night | Second half of the night |
| **Prevalence** | More common | Relatively uncommon |
| **Recall of event** | Amnesia (no recall) | Vivid recall |
| **Common Examples** | Sleep terrors, Somnambulism, Confusional arousals | Nightmares |
| **Next-day behavior** | Normal, completely unaware | May still be frightened |

*Mnemonic to remember timing: **N** comes before **R** in the alphabet, just like **N**REM parasomnias occur in the first half of the night, before **R**EM parasomnias in the second half.*

### Management
*   **Reassurance:** The conditions are typically self-limiting and resolve with age. Reassurance to the parents that the child is not experiencing a seizure or serious psychiatric illness is the primary intervention.
*   **Stress Management:** Identify and address any underlying psychological stress, anxiety, or poor sleep hygiene that may trigger the episodes.
*   **Pharmacotherapy:** Medications are rarely needed, but [[Benzodiazepines]] may occasionally be used for severe, distressing, or refractory cases.
*   **Safety Measures:** For somnambulism, environmental safety (e.g., locking doors, securing stairs) is critical to prevent accidental injury.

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
