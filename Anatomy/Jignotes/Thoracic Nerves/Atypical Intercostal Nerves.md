---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Nerves
up: 477
---

# Atypical Intercostal Nerves

The intercostal nerves are the ventral primary rami of the first eleven thoracic spinal nerves (T1-T11). While typical intercostal nerves (T3-T6) remain strictly confined to their respective intercostal spaces within the [[thoracic wall]], the **atypical intercostal nerves** transcend the boundaries of the thoracic cage to supply adjacent regions such as the upper limb and the anterior abdominal wall. 

The atypical intercostal nerves include **T1, T2, and T7-T11**. 

---

### Classification of Thoracic Ventral Rami

| Nerve Designation | Spinal Segments | Distribution Focus |
| :--- | :--- | :--- |
| **Typical Intercostal Nerves** | T3 – T6 | Strictly confined to the thoracic wall. |
| **Atypical Intercostal Nerves** | T1, T2, T7 – T11 | Extend beyond the thorax to the upper limb or abdomen. |
| **Subcostal Nerve** | T12 | Runs below the 12th rib; supplies the anterior abdominal wall and gluteal region skin. |

---

### Detailed Anatomy of Atypical Intercostal Nerves

#### 1. First Intercostal Nerve (T1)
The ventral primary ramus of the first thoracic nerve is highly specialized as it primarily contributes to the nervous supply of the upper limb.
*   **Course:** The majority of the T1 nerve joins the brachial plexus as its lowest root. 
*   **Atypical Features:** 
    *   It gives a very small branch to the first intercostal space.
    *   It typically lacks a lateral cutaneous branch and an anterior cutaneous branch. 
    *   Because T1 does not adequately supply the skin of the first intercostal space, this cutaneous area is instead innervated by the descending supraclavicular nerves (C3, C4) originating from the [[cervical plexus]].

#### 2. Second Intercostal Nerve (T2)
The second intercostal nerve is atypical primarily due to the distinct path of its lateral cutaneous branch.
*   **Course:** It runs in the second intercostal space but extends its sensory distribution into the arm.
*   **Atypical Features:** The lateral cutaneous branch of T2 forms the intercostobrachial nerve. 
*   **Distribution:** The intercostobrachial nerve crosses the [[axilla]] to supply the skin of the upper medial part of the arm and the axillary floor. 

#### 3. Lower Five Intercostal Nerves (T7 - T11)
These nerves course initially within the intercostal spaces but eventually leave the thoracic cage to supply the abdomen. They are formally referred to as thoraco-abdominal nerves.
*   **Course:** They travel in the intercostal spaces, cross the costal margin, and enter the anterior abdominal wall by passing between the internal oblique muscle and the transversus abdominis muscle.
*   **Distribution:** 
    *   **Motor:** Supply the intercostal muscles and the muscles of the anterior abdominal wall (e.g., [[rectus abdominis]], [[external oblique]], [[internal oblique]], transversus abdominis).
    *   **Sensory:** Supply the skin of the lower thorax and the abdomen, as well as the parietal pleura (peripheral diaphragmatic part) and the parietal peritoneum.

---

### Clinical Significance

*   **Referred Cardiac Pain:** During an ischemic event like myocardial infarction or [[angina pectoris]], cardiac pain is frequently referred to the medial side of the left arm. This occurs because the cardiac pain fibers share spinal cord segments (T1-T5) with the somatic sensory fibers of the intercostobrachial nerve (T2) supplying the arm.
*   **Referred Abdominal Pain:** Pathological conditions in the lower thorax (such as lower lobe [[pneumonia]] or pleurisy) can irritate the lower intercostal nerves (T7-T11). Because these nerves also supply the anterior abdominal wall, the pain can be referred to the abdomen, mimicking an acute abdominal emergency (e.g., appendicitis or cholecystitis).
*   **Herpes Zoster (Shingles):** Viral infection of the posterior root ganglion of an atypical intercostal nerve produces a vesicular rash and severe pain along its specific dermatome, which may extend from the back, across the flank, and down into the abdomen (T7-T11) or the medial arm (T2).

> [!warning] Diagram Alert
> course and distribution of typical and atypical intercostal nerves

---

### Mnemonic

To remember the atypical intercostal nerves (1, 2, 7-11) and where they go:
**"1 and 2 reach for the Shoe (Upper Limb), 7 to 11 go to the Belly (Abdomen)"**
*   **1 & 2**: Supply the upper limb (brachial plexus & intercostobrachial nerve).
*   **7 to 11**: Thoraco-abdominal nerves supplying the abdominal wall.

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
