---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 14
---

# Thyromental Distance

# Thyromental Distance (TMD) in Airway Assessment

The **Thyromental Distance (TMD)** is a crucial clinical measurement performed during the preoperative airway assessment to predict the ease or difficulty of direct laryngoscopy and endotracheal intubation. 

### Definition and Anatomical Landmarks
The thyromental distance is defined as the straight-line distance measured between the **mentum** (the bony prominence of the chin) and the **superior thyroid notch** (the prominent upper border of the thyroid cartilage). 

For an accurate measurement, the patient must be assessed with their neck **fully extended** and mouth closed. 

### Clinical Significance and Physiology
Measuring the TMD is not just about recording a number; it provides a direct anatomical estimation of the **submandibular space**. 

*   **The Submandibular Space:** During direct laryngoscopy, the soft tissues of the pharynx (especially the base of the tongue) must be physically displaced anteriorly into the submandibular space to obtain a clear, direct line of vision to the glottic opening.
*   **Axis Alignment:** A short TMD typically indicates a receding mandible (micrognathia) or a short neck. These anatomic variations create a much more acute angle between the oral and pharyngeal axes. 
*   **Consequence of a Short TMD:** If the distance is too short, there is simply not enough physical room to displace the tongue. Because the acute angle limits the ability to bring the oral, pharyngeal, and laryngeal axes into proper alignment, visualizing the vocal cords becomes exceedingly difficult or even impossible.

### Measurement Technique
1.  Instruct the patient to sit upright.
2.  Ask the patient to extend their head and neck maximally (look up at the ceiling as far as possible) while keeping their mouth closed.
3.  Locate the mentum (tip of the chin) and the superior thyroid notch.
4.  Use a ruler to measure the distance in centimeters, or use the width of your own fingers to estimate the distance.

### Values and Clinical Interpretation

| Measurement (cm) | Fingerbreadth Estimation | Clinical Interpretation | Intubation Difficulty |
| --- | --- | --- | --- |
| **Normal:** $\ge$ 6.5 cm | Greater than 3 fingerbreadths | Adequate submandibular space.<br><ul><li>Good axis alignment expected.</li><li>Plenty of room to displace the tongue.</li></ul> | **Easy** intubation anticipated. |
| **Borderline:** 6.0 to 6.5 cm | Exactly 3 fingerbreadths | Restricted submandibular space.<br><ul><li>Angles are slightly acute.</li></ul> | **Difficult** laryngoscopy likely. |
| **Severe Risk:** < 6.0 cm | Less than 3 fingerbreadths | Severely restricted submandibular space.<br><ul><li>Indicates receding mandible or short neck.</li><li>Axes cannot be aligned.</li></ul> | Laryngoscopy may be **impossible**. |

### Fun Memory Aid: The "Rule of 3"
To easily remember the baseline cut-off for a safe thyromental distance during bedside assessments without a ruler, use the **"3 Fingers for the Neck"** rule, which is a core component of the famous **3-3-2 Rule** of airway assessment:

*   **If 3 fingers fit, the tube will sit!** 
*   Meaning: If you can fit **3 ordinary fingerbreadths** between the patient's chin and their thyroid notch, the patient has a normal TMD (> 6.5 cm), predicting adequate space to perform a smooth laryngoscopy. If they can only fit 2 fingers, you must prepare your difficult airway cart immediately!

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
