---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 276
---

# Premature Contractions

### Overview of Premature Contractions

Premature contractions are cardiac contractions that occur before the expected time in the normal cardiac rhythm. They are also commonly referred to as extrasystoles, premature beats, or ectopic beats. These abnormal impulses originate from ectopic foci outside of the normal sinoatrial node (SA node) pacemaker. 

**Common Causes of Ectopic Foci:**
*   Local areas of myocardial ischemia or [[infarction]].
*   Small calcified plaques pressing against and irritating adjacent cardiac muscle fibers.
*   Toxic irritation of the atrioventricular node (AV node), Purkinje system, or myocardium caused by infections, drugs (e.g., [[digitalis]]), [[nicotine]], or caffeine.
*   Mechanical irritation, which is frequently seen during cardiac catheterization when the catheter tip presses against the endocardium.

*Mnemonic for causes of premature beats:* **MITCH**
*   **M**echanical irritation (catheterization)
*   **I**schemia
*   **T**oxins / Tobacco
*   **C**affeine / Calcified plaques
*   **H**eart disease

> [!warning] Diagram Alert
> an electrocardiogram tracing demonstrating the normal cardiac cycle followed by premature ectopic beats

---

### Types of Premature Contractions

#### 1. Atrial Premature Beats (Atrial Extrasystoles)
An atrial premature beat occurs when an ectopic atrial focus discharges an impulse independently, stimulating the atria before the next expected sinus impulse. 

**ECG Findings:**
*   **[[P wave]]:** Appears earlier than the anticipated sinus P wave. Because the impulse originates outside the sinoatrial node and travels a different path, the configuration of the ectopic P wave is abnormal (e.g., inverted, biphasic, or flattened).
*   **[[PR interval]]:** May be normal or prolonged, representing the time taken for the stimulus to spread through the atria and pass through the AV node.
*   **QRS complex:** Usually entirely normal. Once the impulse reaches the AV node, it proceeds down the normal bundle of His and Purkinje fibers, resulting in normal ventricular depolarization.
*   **Post-extrasystolic Pause:** Followed by a **non-compensatory pause**. The ectopic impulse usually travels back into the sinoatrial node, discharging it and "resetting" its rhythm. 

#### 2. AV Nodal / Junctional Premature Beats
These arise from an ectopic focus within the AV junctional tissues rather than the atria or ventricles. 

**ECG Findings:**
*   **P wave:** Often absent (buried within the QRS) or appears inverted just before or immediately after the QRS complex. This occurs due to *retrograde conduction* of the impulse back up into the atria.
*   **QRS complex:** Typically normal, as the impulse still travels down the normal ventricular conduction pathways.
*   *Note:* Frequent junctional or atrial premature beats can sometimes trigger paroxysmal supraventricular tachycardia.

#### 3. Ventricular Premature Beats (Ventricular Extrasystoles)
Ventricular premature beats (often called PVCs - premature ventricular contractions) arise from an ectopic ventricular focus. 

**ECG Findings:**
*   **P wave:** Not seen before the ectopic QRS complex. The sinus P wave is usually buried within the bizarre QRS complex.
*   **QRS complex:** Greatly prolonged, abnormally wide (>0.12 seconds), bizarre, and often slurred or notched. This occurs because the impulse originates in the ventricular muscle and spreads slowly through the muscle fibers themselves via [[gap junctions]], rather than through the rapid, specialized Purkinje system.
*   **[[T wave]]:** Typically has an abnormal polarity, pointing in the opposite direction of the main QRS deflection (e.g., if the QRS is highly positive, the T wave is inverted).
*   **Post-extrasystolic Pause:** Followed by a **fully compensatory pause**. 

> [!warning] Diagram Alert
> ecg tracings showing a comparison of premature atrial contractions and premature ventricular contractions highlighting the differing pauses

---

### The Compensatory Pause Explained

A major distinguishing feature between atrial and ventricular extrasystoles is the pause that follows the premature beat. 

1.  **Fully Compensatory Pause (seen in Ventricular Extrasystoles):** 
    The ectopic ventricular impulse usually fails to travel backward through the AV node to reach the atria. Therefore, it does not disturb the natural rhythm of the sinoatrial node. The SA node fires at its expected time, but when the regular impulse reaches the ventricles, they are still in their refractory period from the premature beat. The regular beat is "dropped," and the heart waits for the *next* normal SA node impulse. The total time from the beat *before* the premature beat to the beat *after* is exactly equal to two normal cardiac cycles.
2.  **Non-Compensatory Pause (seen in Atrial Extrasystoles):** 
    The ectopic atrial impulse depolarizes the SA node early, resetting its internal clock. The SA node then waits one full cycle length before firing again. The total time between the pre-ectopic beat and the post-ectopic beat is *less than* two full cardiac cycles.

---

### ECG Characteristics Comparison

| Feature | Atrial Extrasystole (PAC) | Junctional Extrasystole (PJC) | Ventricular Extrasystole (PVC) |
| :--- | :--- | :--- | :--- |
| **Origin** | Atrial muscle | AV node / Junction | Ventricular muscle |
| **P wave** | Early and abnormal configuration | Absent or inverted (retrograde) | Absent (or buried in QRS) |
| **PR interval** | Normal or prolonged | Very short or absent | None |
| **QRS complex** | Normal (narrow) | Normal (narrow) | Wide, bizarre, slurred |
| **T wave** | Normal | Normal | Opposite polarity to QRS |
| **Pause** | Non-compensatory | Usually non-compensatory | Fully compensatory pause |

---

### Clinical Significance & The R-on-T Phenomenon

While occasional premature beats can occur in healthy individuals, frequent or multi-focal premature contractions can signify underlying heart disease or severe electrolyte imbalances (such as [[hypokalemia]]).

**The Vulnerable Period (R-on-T Phenomenon):**
A critical danger arises if a ventricular premature beat occurs during the **vulnerable period** of the cardiac cycle. This period coincides with the downslope of the T wave on the electrocardiogram, representing a time of partial and varying spatial repolarization in the myocardium.
*   During this phase, some ventricular fibers are excitable, some are completely refractory, and some conduct impulses very slowly.
*   An ectopic impulse arriving at this exact moment can cause the depolarization wave to break into multiple irregular wavelets, initiating a deadly circus movement or reentry circuit.
*   This specific timing often precipitates ventricular fibrillation, an instantly life-threatening cardiac arrhythmia requiring immediate defibrillation.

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
