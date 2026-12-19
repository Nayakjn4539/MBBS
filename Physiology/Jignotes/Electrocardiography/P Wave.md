---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 237
---

# P Wave

The P wave is the first positive deflection observed on a normal Electrocardiogram (ECG). It represents the electrical activity spreading through the atria, which initiates atrial contraction. 

#### Physiology and Genesis
*   **Origin:** Produced by atrial depolarization initiated by the Sinoatrial node (SA node).
*   **Morphology:** It is typically a small, rounded, upward (positive) deflection, especially in Lead II. 
*   **Amplitude:** The small magnitude (height) of the wave is due to the relatively smaller muscle mass of the atria compared to the ventricles.
*   **Missing Repolarization:** Atrial repolarization occurs immediately after depolarization, but the corresponding wave is rarely seen on an ECG because its low amplitude is completely masked by the massive QRS complex.

#### Normal Characteristics
| Parameter | Normal Value | Clinical Note |
| :--- | :--- | :--- |
| **Duration (Width)** | 0.1 seconds | A prolonged duration indicates atrial enlargement or conduction delay. |
| **Amplitude (Height)** | 0.1 to 0.12 mV | Increased amplitude can indicate right atrial hypertrophy (e.g., *P pulmonale*). |

> [!warning] Diagram Alert
> A standard ECG waveform showing the P wave, QRS complex, and T wave, highlighting the P wave's size and position before the QRS complex

#### Associated ECG Intervals
*   **[[PR Interval]]:** Measured from the onset of the P wave to the onset of the QRS complex. It represents the time taken for the electrical stimulus to spread through the atria and pass through the Atrioventricular node (AV node).
*   **PP Interval:** Measured between the peaks (or beginnings) of two successive P waves. It is primarily used for the calculation of the **atrial rate**.

#### Clinical Significance and Pathologies
Changes in the morphology, rate, or relationship of the P wave to the QRS complex are key diagnostic indicators for various [[cardiac arrhythmias]] and conduction defects:

*   **[[Atrial Fibrillation]]:** P waves are completely absent. They are replaced by rapid, irregular, chaotic fibrillatory waves (f-waves) causing a totally irregular ventricular rate.
*   **[[Atrial Flutter]]:** Normal P waves are absent and replaced by a rapid series of multiple flutter waves that create a classic **saw-tooth appearance** (e.g., 2:1 or 4:1 AV block).
*   **Heart Blocks (AV Blocks):**
    *   ***First-Degree Heart Block:*** Every P wave is followed by a QRS complex, but the PR interval is abnormally prolonged (>0.20 seconds).
    *   ***Second-Degree Heart Block:*** Not all P waves are followed by a QRS complex. The ratio of P waves to QRS complexes is altered (e.g., 2:1 or 3:2). In *Mobitz Type I (Wenckebach phenomenon)*, the PR interval progressively lengthens until a QRS complex is dropped.
    *   ***Third-Degree (Complete) Heart Block:*** Characterized by complete atrioventricular dissociation. The P waves occur regularly but bear absolutely no relationship to the QRS complexes because atrial impulses fail to reach the ventricles.
*   **Electrolyte Imbalances:**
    *   ***Severe [[Hyperkalemia]]:*** As plasma potassium levels become dangerously high (approaching 10 mEq/L), the P wave gradually flattens and completely disappears.

#### Mnemonic for the P Wave
To easily remember the core concepts of the P wave, think of the **3 P's**:
*   **P**recedes the QRS complex.
*   **P**etite in size (because atria are smaller than ventricles).
*   **P**umps the atria (atrial depolarization).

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
