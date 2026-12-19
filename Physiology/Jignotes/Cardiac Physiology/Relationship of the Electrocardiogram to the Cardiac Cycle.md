---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 165
---
# Relationship of the Electrocardiogram to the Cardiac Cycle

The cardiac cycle consists of the sequential electrical and mechanical events occurring in the [[heart]] during a single beat. The electrocardiogram (ECG) is the graphic record of these electrical activities. A fundamental rule of cardiac physiology is that **electrical events (depolarization and repolarization) always precede their corresponding mechanical events (systole and diastole).**

> [!warning] Diagram Alert
> Wiggers diagram showing the temporal correlation between electrocardiogram waves cardiac chamber pressures ventricular volume and heart sounds

### Correlation of Specific ECG Waves with Mechanical Events

#### 1. The [[P Wave]] and Atrial Systole
*   **Electrical Event:** The P wave represents atrial depolarization, initiated by the sinoatrial node (SA node).
*   **Mechanical Correlation:** Shortly after the onset of the P wave, the atria contract (atrial systole). This contraction acts as a "primer pump," pushing the final 20% of blood volume into the ventricles, completing the ventricular filling phase.

#### 2. The [[PR Interval]] and [[AV Nodal Delay]]
*   **Electrical Event:** The PR interval is the time from the beginning of the P wave to the beginning of the QRS complex.
*   **Mechanical Correlation:** This interval includes the physiological delay of the electrical impulse at the atrioventricular node (AV node). This delay (approximately 0.1 seconds) is crucial as it allows the atria to finish contracting and completely fill the ventricles *before* ventricular systole begins. 

#### 3. The QRS Complex and Ventricular Systole
*   **Electrical Event:** The QRS complex represents ventricular depolarization, as the impulse spreads rapidly through the bundle of His and Purkinje fibers. 
*   **Mechanical Correlation:** Ventricular systole begins near the end of the [[R wave]]. 
    *   The sharp rise in ventricular pressure immediately follows the QRS complex, marking the onset of isovolumetric contraction (IVC).
    *   Once ventricular pressure exceeds aortic and pulmonary pressures, the semilunar valves open, initiating the rapid ejection phase.

#### 4. The [[T Wave]] and Ventricular Diastole
*   **Electrical Event:** The T wave signifies ventricular repolarization (the recovery of the ventricular resting membrane potential).
*   **Mechanical Correlation:** Ventricular relaxation begins just as the T wave concludes. 
    *   The drop in ventricular pressure immediately following the T wave initiates isovolumetric relaxation. 
    *   The total duration of ventricular contraction is largely a function of the action potential's duration, meaning mechanical contraction continues until just after the T wave ends.

#### 5. The [[U Wave]]
*   **Electrical Event:** The U wave is occasionally seen following the T wave and represents the slow repolarization of the papillary muscles.
*   **Mechanical Correlation:** Ensures that the papillary muscles remain contracted for the full duration of ventricular systole to prevent the prolapse of the atrioventricular valves (AV valves).

---

### Temporal Relationship with [[Heart Sounds]]

The electrocardiogram is highly correlated with the mechanical closure of heart valves, which produces the primary heart sounds (HS) heard on auscultation:

*   **First Heart Sound (HS1 / S1):** Occurs almost simultaneously with the R wave of the QRS complex. It is caused by the closure of the atrioventricular valves (mitral and tricuspid) marking the onset of isovolumetric contraction.
*   **Second Heart Sound (HS2 / S2):** Occurs exactly at the end of the T wave. It is caused by the closure of the semilunar valves (aortic and pulmonary) marking the onset of isovolumetric relaxation.
*   **Third Heart Sound (HS3 / S3):** Occurs during the middle-to-late portion of the [[TP segment]] (between the T wave and the next P wave), corresponding to the rapid filling phase of the ventricles.
*   **Fourth Heart Sound (HS4 / S4):** When present (often pathologic), it strictly coincides with the P wave, resulting from forceful atrial contraction against a stiff ventricle.

---

### Summary Table: ECG, Mechanical Events, and Heart Sounds

| ECG Wave / Segment | Electrical Event | Mechanical Event Followed | Associated Heart Sound |
| :--- | :--- | :--- | :--- |
| **P Wave** | Atrial Depolarization | Atrial Systole | HS4 (if present) |
| **[[PR Segment]]** | AV Nodal Delay | Completion of Ventricular Filling | None |
| **QRS Complex** | Ventricular Depolarization | Isovolumetric Contraction & Ejection | HS1 (at the R wave) |
| **[[ST Segment]]** | Plateau phase of Action Potential | Ventricular Ejection continues | None |
| **T Wave** | Ventricular Repolarization | Isovolumetric Relaxation | HS2 (at the end of T wave) |
| **U Wave** | Repolarization of Papillary Muscles | Late Ventricular Diastole | None |

> **Mnemonic for the ECG Sequence:** 
> *â€œ**P**lease **Q**uietly **R**est **S**o **T**omorrow **U**nveilsâ€*
> **P** = P wave (Atrial depolarization)
> **QRS** = QRS complex (Ventricular depolarization)
> **ST** = ST segment (Plateau)
> **T** = T wave (Ventricular repolarization)
> **U** = U wave (Papillary repolarization)
>
> *Rule of thumb:* **E**lectrical always precedes **M**echanical (**E** before **M**). The spark happens before the squeeze!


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
