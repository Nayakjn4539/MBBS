---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 254
---

# Chest Leads

### Chest (Precordial) Leads (V1-V6)

The precordial leads (V1 to V6) are unipolar leads used in routine electrocardiography to record the electrical activity of the heart from the transverse or horizontal plane. 

#### Basic Principles of Precordial Leads
*   **Exploring Electrode:** An active or exploring electrode is placed directly on specific anatomical landmarks on the chest surface.
*   **Indifferent Electrode:** The reference point is Wilson's central terminal, which is created by connecting the right arm, left arm, and left leg electrodes together through high electrical resistance. This terminal is maintained at a zero electrical potential.
*   **Grounding:** The right leg electrode serves as a grounding electrode to avoid and minimize electrical interference.

#### Anatomical Placement of Chest Leads
Precise anatomical placement is critical for accurate electrocardiogram recording and interpretation.

| Lead | Anatomical Placement |
| :--- | :--- |
| **V1** | Right 4th intercostal space at the right border of the sternum. |
| **V2** | Left 4th intercostal space at the left border of the sternum. |
| **V3** | Halfway between V2 and V4. |
| **V4** | Left 5th intercostal space on the midclavicular line. |
| **V5** | Left 5th intercostal space on the anterior axillary line. |
| **V6** | Left 5th intercostal space on the midaxillary line. |

*(Note: In special clinical scenarios, additional leads V7, V8, and V9 can be placed in the 5th intercostal space extending sequentially to the posterior axillary line, scapular line, and paraspinal line to investigate the posterior heart.)*

> [!warning] Diagram Alert
> Anatomical placement of the 6 precordial (chest) leads V1-V6 on the human thorax

#### Heart Regions Evaluated
Because the chest leads are situated very close to the heart, they primarily record the electrical potential of the cardiac musculature immediately beneath each respective electrode. 
*   **V1 and V2:** Overlie the right ventricle. They primarily view the interventricular septum.
*   **V3 and V4:** Overlie the precordium, representing the transitional zone between the right and left ventricles. They view the anterior wall of the left ventricle.
*   **V5 and V6:** Overlie the left ventricle and specifically view its lateral wall.

*Mnemonic for Precordial Lead Groupings:*
**S-A-L**
*   **S**eptal: V1 & V2
*   **A**nterior: V3 & V4
*   **L**ateral: V5 & V6

#### Normal ECG Morphology in Precordial Leads
The morphological progression of the QRS complex across the chest leads reflects the anatomical orientation of ventricular depolarization relative to the exploring electrode.

1.  **V1 and V2 (Right-sided leads):** 
    *   The QRS complex is mainly negative in a normal heart. 
    *   *Mechanism:* Ventricular depolarization initially moves across the midportion of the septum from left to right, heading toward the V1/V2 electrodes and causing a small initial upward deflection (*r wave*). However, the major mass of the ventricular muscle subsequently depolarizes downward and away from these electrodes toward the left apex, causing a prominent downward deflection (*S wave*).
2.  **V3 and V4 (Transitional leads):** 
    *   The QRS complex typically transitions from predominantly negative to predominantly positive. The lead where the R wave and S wave are equal in amplitude is known as the transitional zone.
3.  **V5 and V6 (Left-sided leads):** 
    *   The QRS complex is mainly positive. 
    *   *Mechanism:* Initial septal depolarization moves away from V5/V6, causing a small initial downward deflection (*q wave*). The massive left ventricular free wall then depolarizes directly toward the electrodes, causing a very large, tall *R wave*. This may be followed by a moderate *S wave* as late depolarization moves back toward the base of the heart.
4.  **[[T wave]] Progression:** 
    *   The normal T wave represents ventricular repolarization and generally follows the same directional polarity as the QRS complex. 
    *   It is normally positive (upright) in the left-sided leads (V2 through V6). In lead V1, the T wave may be either positive or negative in completely normal individuals.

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
