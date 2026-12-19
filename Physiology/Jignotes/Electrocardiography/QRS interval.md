---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 246
---

# QRS interval

### QRS Complex and QRS Interval

The QRS complex is the principal waveform seen on a standard electrocardiogram (ECG). It primarily represents the spread of an electrical impulse through the musculature of the ventricles, signifying ventricular depolarization. This electrical event occurs immediately before the mechanical contraction of the ventricles (ventricular systole). 

> [!warning] Diagram Alert
> representation of a normal ecg waveform highlighting the qrs complex with its distinct q wave, r wave, and s wave components

#### Normal Values and Characteristics
*   **Duration:** Normally ranges from **0.08 to 0.10 seconds** (2 to 2.5 small squares on standard ECG paper). A duration exceeding 0.11 seconds is considered abnormally prolonged.
*   **Amplitude (Voltage):** 
    *   **Limb leads** (I, II, III, aVR, aVL, aVF): The total amplitude should be **$\ge$ 5 mm**.
    *   **Chest leads** (V1-V6): The total amplitude should be **$\ge$ 10 mm**.

#### Morphological Components of the QRS Complex
The complex is composed of three distinct waves. Depending on the specific ECG lead and the electrical axis of the heart, one or more of these waves may be absent or appear differently.

| Wave | Definition & Deflection | Physiological & Anatomical Significance | Lead Dominance |
| :--- | :--- | :--- | :--- |
| **[[Q wave]]** | First negative deflection before an R wave | Represents early depolarization along the bundle branches, Purkinje fibers, and the interventricular septum (depolarizing from left to right). | Small, normal Q waves may be seen in various leads. |
| **[[R wave]]** | First positive deflection | Represents the major spread of depolarization from the subendocardial muscle layer to the subepicardial muscle layer of the ventricles. | Dominant in leads I, II, V4, V5, V6. |
| **[[S wave]]** | First negative deflection following an R wave | Represents late depolarization of the posterobasal portion of the left ventricle and the pulmonary conus. | Dominant in leads aVR, V1, V2. |

*Mnemonic:* To remember the order of ventricular depolarization layers: **"S-E-E"** -> **S**ub**E**ndocardium to **E**picardium.

#### Clinical Pathology and Abnormalities

##### 1. Pathological Q Waves
A normal Q wave is small. A **pathological Q wave** is defined as having a depth greater than 25% of the ensuing R wave height, or a duration greater than 0.04 seconds.
*   **Causes:** 
    *   Acute or old **[[Myocardial Infarction)|myocardial infarction]]** (MI). Deep Q waves are a classic sign of dead/infarcted myocardial tissue.
    *   [[Dilated cardiomyopathy]]
    *   [[Hypertrophic cardiomyopathy]]

##### 2. Prolonged (Widened) QRS Complex
A widened QRS complex (> 0.11 seconds) indicates that the normal, rapid conduction pathways through the ventricles are blocked or bypassed, forcing the electrical signal to travel slowly through regular muscle tissue.
*   **Causes:**
    *   **Bundle branch block**: Either right bundle branch block (RBBB) or left bundle branch block (LBBB).
    *   **[[Hyperkalemia]]**: Elevated extracellular potassium levels result in tall, peaked T waves and a prolonged, wide QRS complex.
    *   **Ventricular Ectopy/Arrhythmias**: Such as premature ventricular contractions (PVCs) or ventricular tachycardia, where the impulse originates below the atrioventricular node and bypasses the high-speed Purkinje system.

##### 3. High-Voltage QRS Complexes
High-voltage QRS complexes are characterized by tall R waves and deep S waves exceeding normal amplitude thresholds.
*   **Causes:**
    *   Primarily caused by increased muscle mass, or **ventricular hypertrophy**. 
    *   **Left ventricular hypertrophy (LVH):** Often secondary to systemic arterial hypertension or [[aortic stenosis]].
    *   **Right ventricular hypertrophy (RVH):** Often secondary to [[pulmonary hypertension]] or [[pulmonary stenosis]].

#### Mean QRS Axis (Mean Cardiac Vector)
The mean QRS axis represents the average direction of the electrical depolarization vector through the ventricles in the frontal plane.

*   **Normal Axis:** **-30° to +110°** (often broadly stated as 0° to +90° depending on exact clinical criteria). 
*   **Left Axis Deviation (LAD):** Axis falls to the left of -30°. 
    *   *Causes:* Left ventricular hypertrophy, Wolff-Parkinson-White syndrome (WPW), left bundle branch block.
*   **Right Axis Deviation (RAD):** Axis falls to the right of +110°. 
    *   *Causes:* Right ventricular hypertrophy, dextrocardia, right bundle branch block.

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
