---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 241
---

# T wave

### Definition and Physiological Basis
The T wave is an essential component of the normal electrocardiogram (ECG) that represents the electrical activity associated with ventricular repolarization. 
*   **Cardiac Cycle Correlation:** The electrical event of the T wave temporally corresponds with the second heart sound (HS 2).
*   **Physiological Polarity:** Despite representing repolarization (which is electrically opposite to depolarization), the normal T wave is a positive deflection. This occurs because the physical direction of ventricular repolarization proceeds from the epicardium to the endocardium, which is opposite to the direction of depolarization. 
*   **Amplitude Factor:** The T wave is relatively large because the ventricular muscle mass involved in the repolarization process is substantial.

> [!warning] Diagram Alert
> representation of a normal ECG waveform highlighting the T wave and its relation to the QRS complex and ST segment

### Morphological Characteristics
Under normal physiological conditions, the T wave possesses distinct morphological and directional features depending on the ECG leads used:
*   **Concordance:** The T wave normally follows the same direction as the major deflection of the QRS complex.
*   **Precordial Leads:** The T wave is characteristically positive in the left-sided [[chest leads]] (such as lead V5 and lead V6) and in lead V2. In lead V1, the T wave may present as either positive or negative normally.

### Relationship to ECG Intervals and Segments
The T wave serves as a crucial anatomical boundary for several clinically significant ECG measurements:
*   **[[ST Segment]]:** The isoelectric line that lies between the end of the QRS complex (specifically the J point) and the beginning of the T wave.
*   **ST Interval:** The time interval measured from the J point to the absolute end of the T wave, representing the complete period of ventricular repolarization.
*   **[[QT Interval]]:** Measured from the beginning of the QRS complex to the end of the T wave, encompassing both ventricular depolarization and ventricular repolarization.

### Pathological T Wave Alterations
Deviations in T wave morphology are critical indicators of electrolyte imbalances, myocardial ischemia, or [[Myocardial Infarction)|myocardial infarction]].

| Pathology/Condition | Characteristic T Wave Alteration | Associated ECG Findings |
| :--- | :--- | :--- |
| **[[Hyperkalemia]]** | Tall, slender, and peaked T waves | Prolonged QRS complex, normal [[PR interval]] initially |
| **[[Hypokalemia]]** | Flattened or inverted T waves | Prominent [[U wave]], prolonged PR interval, ST segment depression |
| **[[Hypercalcemia]]** | Flat T waves | Shortened QT interval |
| **Myocardial Ischemia** | Inverted T waves | ST segment depression |
| **Myocardial Infarction (Late Pattern)** | Symmetrically and deeply inverted T waves | Appears days/weeks post-MI in leads that previously showed ST elevation; gradually returns to normal after months to years |
| **Digitalis Toxicity** | Biphasic T waves | Various conduction blocks or [[Common pre-operarive problems and management#Arrhythmias\|arrhythmias]] |

### Clinical Mnemonics
To easily recall the effects of potassium levels on the T wave:
*   **Hyperkalemia:** Think of **"Tall Tents"** (Peaked, tent-like T waves) because the potassium is *high* and building a tent.
*   **Hypokalemia:** Think of **"Flat Tires and U-Turns"** (Flat/Inverted T waves with a prominent U wave) because the potassium is *low* and running out of air.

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
