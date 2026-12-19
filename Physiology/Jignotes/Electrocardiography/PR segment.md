---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 245
---

# PR segment

### PR Segment in Electrocardiography

The PR segment is the flat, isoelectric line on an electrocardiogram (ECG) tracing that connects the end of the [[P wave]] to the beginning of the QRS complex (or the Q wave, if present). 

> [!warning] Diagram Alert
> visual representation of a normal ECG tracing highlighting the exact location of the PR segment versus the PR interval

#### Physiological Basis and Function
*   **Conduction Pathway**: It represents the time taken for the electrical impulse to travel from the AV node, through the bundle of His, the left and right bundle branches, and into the Purkinje fibers. 
*   **AV Nodal Delay**: The most critical physiological event during the PR segment is the [[AV nodal delay]]. The impulse slows down significantly as it passes through the AV node.
*   **Mechanical Purpose**: This built-in electrical delay allows for the completion of atrial systole (atrial contraction) and ensures adequate ventricular filling before the onset of ventricular systole (ventricular contraction). Without this delay, the atria and ventricles would contract nearly simultaneously, severely compromising [[cardiac output]].

#### PR Segment vs. [[PR Interval]]
It is crucial not to confuse the segment with the interval. They represent related but distinct electrophysiological events:

| Feature | PR Segment | PR Interval |
| :--- | :--- | :--- |
| **Measurement** | From the **end** of the P wave to the **start** of the QRS complex. | From the **start** of the P wave to the **start** of the QRS complex. |
| **Electrical Event** | Only the conduction delay through the AV node and His-Purkinje system. | Atrial depolarization PLUS the conduction delay through the AV node. |
| **Normal Duration** | Variable (typically 0.05 to 0.12 seconds). | 0.12 to 0.20 seconds. |
| **Baseline Status** | Normally isoelectric (flat) on the ECG. | Not isoelectric; contains the upward/downward deflection of the P wave. |

#### Clinical Significance and Pathologies
While the PR interval is frequently used to diagnose heart blocks, changes strictly within the PR segment (either in duration or baseline elevation/depression) hold their own distinct diagnostic value:

*   **PR Segment Depression**: 
    *   **[[Acute Pericarditis]]**: The hallmark finding is widespread ST segment elevation coupled with PR segment depression across most leads (except aVR, where it is elevated). 
    *   **Atrial Ischemia / Atrial Infarction**: Can cause deviations in the PR segment, though less common than ventricular ischemia.
*   **Prolonged Duration**: 
    *   **First-Degree AV Block**: Characterized by a prolonged PR interval (> 0.20 seconds), but the actual delay anatomically and physiologically occurs during the PR segment phase (within the AV node or His bundle).
*   **Shortened Duration**: 
    *   **Pre-excitation Syndromes**: Conditions like Wolff-Parkinson-White syndrome (WPW) or Lown-Ganong-Levine syndrome feature accessory electrical pathways that bypass the normal AV nodal delay. This causes a short PR segment and interval, and in WPW, a characteristic slurred upstroke on the QRS complex called a delta wave.

> **Mnemonic:** 
> To remember the physiological purpose of the PR segment and AV nodal delay:
> **PR** stands for "**P**ause and **R**est". The electrical signal *pauses* and *rests* at the AV node to give the ventricles time to fill with blood!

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
