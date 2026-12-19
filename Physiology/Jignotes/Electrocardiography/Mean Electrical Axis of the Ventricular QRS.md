---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 258
---

# Mean Electrical Axis of the Ventricular QRS

The mean electrical axis (MEA) or mean QRS vector represents the average direction and magnitude of the cardiac vector during ventricular depolarization. It dictates the net direction of electrical current flow through the ventricles during the cardiac cycle. The axis is determined by analyzing the QRS complex across the six frontal plane leads of the electrocardiogram (ECG).

#### The Hexaxial Reference System
The hexaxial reference system is used to calculate the exact angle of the electrical axis in the frontal plane. It is derived from [[Standard Bipolar Limb Leads#Einthoven's Triangle|Einthoven's triangle]] (Standard Limb Leads) and the augmented limb leads.

| ECG Lead | Assigned Angle | Positive Pole Location |
| :--- | :--- | :--- |
| **Lead I** | 0° | Left arm |
| **Lead II** | +60° | Left leg |
| **aVF** | +90° | Left leg (straight down) |
| **Lead III** | +120° | Left leg |
| **aVL** | -30° | Left arm (upward) |
| **aVR** | -150° | Right arm |

> [!warning] Diagram Alert
> Hexaxial reference system showing angles and axes of all six frontal plane leads over the chest
> [!warning] Diagram Alert
> Einthoven triangle demonstrating the calculation of the mean QRS vector using perpendicular projections

#### Normal Range and Axis Deviations
The normal direction of the mean QRS vector is generally defined as falling between **-30° and +110°**. Deviations beyond this range indicate possible structural or conduction abnormalities in the myocardium. 

| Axis Classification | Angle Range | Interpretation |
| :--- | :--- | :--- |
| **Normal Axis** | -30° to +110° | Normal ventricular depolarization directed downward and to the left. |
| **Left Axis Deviation (LAD)** | -30° to -90° | Current flows disproportionately toward the left. |
| **Right Axis Deviation (RAD)** | +110° to +180° | Current flows disproportionately toward the right. |
| **Extreme Axis Deviation** | -90° to -180° | Also called "No Man's Land" or Northwest Axis. |

#### Quick Determination of the Mean Electrical Axis (Quadrant Method)
You can quickly estimate the electrical axis by looking at the net deflection (positive or negative) of the QRS complex in **Lead I** and **Lead aVF**.

*   **Normal Axis:** Lead I is POSITIVE (Up) & aVF is POSITIVE (Up).
*   **Left Axis Deviation:** Lead I is POSITIVE (Up) & aVF is NEGATIVE (Down).
*   **Right Axis Deviation:** Lead I is NEGATIVE (Down) & aVF is POSITIVE (Up).
*   **Extreme Axis Deviation:** Lead I is NEGATIVE (Down) & aVF is NEGATIVE (Down).

> **Mnemonic for QRS Axis Estimation:** 
> Look at the "thumbs" (the direction of the major QRS deflection) in Lead I and Lead aVF:
> *   **Two Thumbs UP** 👍 👍 = **Normal Axis** (Everything is good!)
> *   **L**ead I is Up, aVF is Down = **L**eaving each other = **L**eft Axis Deviation.
> *   **R**ead I is Down, aVF is Up = **R**eaching toward each other = **R**ight Axis Deviation.
> *   **Two Thumbs DOWN** 👎 👎 = **Extreme Axis** (No Man's Land - something is very wrong!)

#### Isoelectric Lead Method (Precise Axis Calculation)
To find the exact angle of the mean electrical axis:
1. Find the most isoelectric lead (the lead where the positive and negative deflections of the QRS complex are most equal, summing to nearly zero).
2. The mean electrical axis is exactly perpendicular (90° away) to this isoelectric lead.
3. Look at the perpendicular lead to determine if the axis is pointing toward its positive pole (if the QRS is positive) or away from it (if the QRS is negative). 
*(e.g., If Lead III is isoelectric, the perpendicular lead is aVR. If aVR is heavily negative, the axis is pointing away from -150°, placing it at +30°, which is a Normal Axis.)*

#### Clinical Significance of Axis Deviations

**1. Left Axis Deviation (LAD)**
Occurs when the ventricular muscle mass on the left side is disproportionately enlarged or if there is a conduction delay to the left side.
*   **Left ventricular hypertrophy (LVH):** Frequently caused by chronic systemic arterial hypertension or [[aortic stenosis]].
*   **Left anterior fascicular block (LAFB):** A defect in the anterior fascicle of the left bundle branch.
*   **Inferior myocardial infarction:** Dead tissue inferiorly means electrical forces point away, toward the left and superiorly.
*   **Normal variant** in obese individuals or pregnant women (due to diaphragm pushing the heart upward and horizontally).

**2. Right Axis Deviation (RAD)**
Occurs when electrical forces are pulled toward the right side of the heart.
*   **Right ventricular hypertrophy (RVH):** Usually caused by [[pulmonary hypertension]], chronic obstructive pulmonary disease (COPD), or pulmonary valve stenosis.
*   **Right bundle branch block (RBBB):** Delayed right-sided depolarization pulls the late vectors to the right.
*   **Lateral myocardial infarction:** Infarction of the lateral left ventricular wall pushes vectors away, toward the right.
*   **Normal variant** in tall, thin individuals (vertical heart orientation).

**3. Extreme Axis Deviation**
Very rare and implies severe derangement.
*   Often a sign of ventricular tachycardia (impulse originating from the apex and traveling upward).
*   Can occur in severe right ventricular hypertrophy or [[hyperkalemia]].
*   Can be a simple artifact due to misplacement of ECG limb leads (reversed arm electrodes).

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
