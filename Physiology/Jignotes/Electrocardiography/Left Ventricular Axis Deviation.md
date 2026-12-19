---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 259
---

# Left Ventricular Axis Deviation

### Definition and Diagnostic Criteria
Left Axis Deviation (LAD) is an electrocardiographic finding indicating that the mean QRS vector (the net overall direction of the heart's electrical activity during ventricular depolarization) is shifted abnormally to the left. 

*   **Normal QRS Axis**: Normally, the mean cardiac vector lies between **-30° and +110°**.
*   **LAD Criterion**: LAD is present when the calculated mean QRS axis falls to the left of **-30°** (between -30° and -90°).

**Quick ECG Identification Method**
To quickly assess the electrical axis using the hexaxial reference system, clinicians evaluate the net deflection of the QRS complex in the standard limb leads:
*   **Lead I**: Predominantly *positive* (upward deflection).
*   **Lead aVF**: Predominantly *negative* (downward deflection).
*   *Note*: To confirm true LAD (more negative than -30°) rather than a physiologic leftward shift, **Lead II** should also display a predominantly *negative* QRS complex.

> **Mnemonic:** **L**eft **L**eaves. In Left Axis Deviation, the QRS complexes in Lead I and Lead aVF (or Lead II) point away from each other (Lead I points *up*, aVF/II points *down*), as if they are **leaving** each other.

> [!warning] Diagram Alert
> Hexaxial reference system displaying the normal QRS axis range versus the left axis deviation range, and corresponding waveforms for Lead I and Lead aVF.

### Major Etiologies of Left Axis Deviation
The two most common pathological causes of a prominent leftward shift in the cardiac vector are **Left Ventricular Hypertrophy** and **Left Bundle Branch Block**.

| Etiology | Key Features & Associations |
| :--- | :--- |
| **Left Ventricular Hypertrophy (LVH)** | Usually caused by an excessive hemodynamic load on the heart, most commonly due to systemic arterial hypertension. Generates a high-voltage QRS complex. |
| **Left Bundle Branch Block (LBBB)** | Occurs when the left branch of the Purkinje system is blocked. Strongly shifts the axis because the right ventricle depolarizes well before the left. Features a greatly prolonged QRS complex. |

### Pathophysiological Mechanisms

#### 1. Left Ventricular Hypertrophy (LVH)
When a person suffers from [[Systemic hypertension|hypertension]] or conditions like [[aortic stenosis]], the left ventricle must pump against increased pressure. This leads to compensatory [[Remodeling of Muscle#Muscle Hypertrophy|muscle hypertrophy]] (increased cardiac muscle mass).
*   **Vector Shift**: The increased quantity of myocardium generates a much stronger electrical potential than normal. Because the left ventricle is anatomically located to the left and posteriorly, the excessively large electrical forces pull the mean QRS vector towards the left and posteriorly, causing LAD.
*   **Associated ECG Findings**: 
    *   **High-voltage ECG complexes**: The sum of the voltages of the QRS complexes in the three standard leads is often greater than 4 millivolts. 
    *   In precordial leads, the [[R wave]] becomes very prominent (amplitude > 25 mm) in left-sided leads such as V5 and V6.
    *   **T wave inversion** may be seen in Lead V6.
    *   Slightly prolonged QRS duration.

#### 2. Left Bundle Branch Block (LBBB)
Under normal circumstances, the lateral walls of both ventricles depolarize simultaneously, and their electrical potentials largely neutralize each other. 
*   **Vector Shift**: If the left bundle branch is blocked, the cardiac impulse spreads through the healthy right ventricle first.
*   The impulse then slowly travels cell-by-cell through the ordinary ventricular muscle to reach the left ventricle. 
*   Because the right side has already finished depolarizing, the delayed depolarization of the left side is entirely un-neutralized. This late, massive electrical vector points directly to the left, causing an extreme axis deviation.
*   **Associated ECG Findings**: Because cell-to-cell conduction is much slower than conduction via the Purkinje fibers, LBBB results in a greatly prolonged QRS complex.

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
