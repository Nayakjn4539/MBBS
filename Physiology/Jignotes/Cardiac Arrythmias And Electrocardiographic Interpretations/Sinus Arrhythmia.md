---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 270
---

# Sinus Arrhythmia

### Definition and Overview

Sinus Arrhythmia (specifically [[Neural Control of Heart Rate#Respiratory Sinus Arrhythmia|respiratory sinus arrhythmia]]) is a normal, physiological variation in the heart rate that fluctuates in synchrony with the respiratory cycle. The impulses still originate normally from the sinoatrial node (SA node), but the timing of these discharges varies.

*   **During Inspiration:** The heart rate gradually increases (mild [[tachycardia]]).
*   **During Expiration:** The heart rate gradually decreases (mild [[bradycardia]]).

### Pathophysiology and Mechanisms

The fluctuation in heart rate is primarily driven by alterations in vagal tone from the parasympathetic nervous system acting on the sinoatrial node.

1.  **Central Medullary Interaction:** There is a "spillover" of signals from the medullary respiratory center to the adjacent cardioinhibitory center during the inspiratory phase of respiration, which transiently inhibits vagal output.
2.  **Pulmonary Stretch Receptors:** Inflation of the lungs activates pulmonary stretch receptors. These receptors send afferent signals via the vagus nerve that reflexively inhibit the cardioinhibitory center, further reducing vagal tone and increasing the heart rate.
3.  **Hemodynamic Changes (Bainbridge reflex):** Inspiration creates negative intrathoracic pressure, which increases [[venous return]] to the right atrium. The stretch of the right atrium activates the Bainbridge reflex, leading to a compensatory increase in heart rate.

> **Mnemonic:** 
> **IN**spiration = **IN**creases HR. 
> **EX**piration = **EX**hausts (slows) HR.

### Electrocardiographic (ECG) Interpretation

On an electrocardiogram, the morphology of the individual waveforms remains entirely normal; the only abnormality is the variable timing between the cardiac cycles.

| ECG Feature | Observation in Sinus Arrhythmia |
| :--- | :--- |
| **[[P wave]]** | Normal morphology, upright in leads I, II, and aVF. Identical configuration for each beat. |
| **[[PR interval]]** | Constant and within normal limits (0.12–0.20 seconds). |
| **QRS complex** | Normal duration and morphology. |
| **PP interval / RR interval** | Rhythmically variable. Shortens during inspiration and lengthens during expiration. |

> [!warning] Diagram Alert
> electrocardiogram strip showing variability of RR intervals corresponding to inspiration and expiration

### Clinical Assessment and Evaluation

*   **Cardiotachometer Findings:** A cardiotachometer (an instrument that continuously records the duration of the interval between successive QRS complexes) reveals that heart rate increases and decreases by no more than 5% during quiet respiration. However, during deep respiration, the heart rate can fluctuate by as much as 30% with each respiratory cycle.
*   **Target Population:** It is a ubiquitous finding in healthy children and young adults. Its presence is generally considered an indicator of good cardiovascular health and robust autonomic reflex function.
*   **Effect of Aging and Disease:** Respiratory sinus arrhythmia tends to diminish with advancing age and can be absent in states of autonomic neuropathy (e.g., diabetic neuropathy) or [[heart failure]].
*   **Pharmacological Blockade:** Because the phenomenon relies on cyclical changes in parasympathetic outflow, the administration of an anticholinergic agent like [[atropine]] (or performing a vagotomy) will completely abolish the arrhythmia, resulting in a steady, regular heart rate.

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
