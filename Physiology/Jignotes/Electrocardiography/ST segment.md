---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 248
---

# ST Segment

The ST segment is a critical component of the electrocardiogram (ECG) tracing that provides vital information regarding the electrical and ischemic status of the heart. 

### Definition and Normal Characteristics
*   **Anatomical Position on ECG:** The ST segment is the flat section of the ECG tracing that starts at the end of the QRS complex and ends at the beginning of the [[T wave]].
*   **The J point:** The exact junction where the QRS complex ends and the ST segment begins is known as the J point. 
*   **Physiological Correlation:** It represents the **plateau phase** of the [[ventricular action potential]]. During this phase, there is an isoelectric period where the ventricles are fully depolarized, meaning there is normally no net electrical current flowing through the myocardium.
*   **Normal Values:** 
    *   The normal ST segment is isoelectric (flat and on the baseline).
    *   Minor variations can be completely normal: A slight ST depression of less than 0.5 mm is generally not abnormal.
    *   Mild ST elevation up to 1 mm in the limb leads and chest leads V5 and V6, and up to 2 mm in leads V1 through V4, may also be considered a normal variant.

> [!warning] Diagram Alert
> diagram of a normal ECG waveform highlighting the QRS complex, J point, ST segment, and T wave, with an emphasis on the isoelectric baseline

---

### Pathological Alterations of the ST Segment

Changes in the elevation or depression of the ST segment relative to the isoelectric baseline are hallmark indicators of specific cardiac and systemic pathologies.

#### 1. ST Elevation
ST elevation is a primary indicator of severe cardiac injury. It is typically defined as an abnormal upward shift of the segment.
*   **[[Myocardial Infarction)|Acute Myocardial Infarction]] (AMI):** ST elevation is the hallmark sign of a transmural infarct in the electrocardiographic leads overlying the damaged area of the myocardium.
    *   *Mechanism of Injury Current:* The interruption of blood supply during an acute myocardial infarction causes three major membrane abnormalities: abnormally rapid repolarization, decreased resting membrane potential, and delayed depolarization. This creates a "current of injury" flowing between normal and infarcted tissue, altering the baseline and presenting as an elevated ST segment.
    *   *Example:* A septal myocardial infarction presents with ST elevation specifically in leads V1, V2, and V3.
*   **[[Acute Pericarditis]]:** Another major cause of widespread ST elevation across multiple leads.

#### 2. ST Depression
ST depression is a downward shift of the segment below the baseline.
*   **Myocardial Ischemia:** It is the most common and classic ECG manifestation of cardiac ischemia (inadequate oxygen supply without full cell death).
*   **Reciprocal Changes in AMI:** In the setting of an acute myocardial infarction, leads situated on the opposite side of the heart from the infarcted area will typically display reciprocal ST depression.
*   **[[Hypokalemia]]:** Low serum potassium levels classically present with ST depression, along with a prominent [[U wave]], inverted T wave, and prolonged [[PR interval]].

#### 3. Alterations in ST Segment Duration
Certain electrolyte abnormalities affect the length of the ST segment without necessarily shifting its vertical position:
*   **[[Hypocalcemia]]:** Causes a noticeably prolonged ST segment, which ultimately leads to an increased [[QT interval]] length.

---

### Summary of ST Segment Abnormalities

| Pathology / Condition | Typical ST Segment Alteration | Additional ECG Features |
| :--- | :--- | :--- |
| **Acute Myocardial Infarction** | **ST Elevation** (in localized leads) | Pathological Q waves, reciprocal ST depression |
| **Myocardial Ischemia** | **ST Depression** | May have inverted T wave |
| **Acute Pericarditis** | **ST Elevation** (diffuse/widespread) | PR depression (often present) |
| **Hypokalemia** | **ST Depression** | Prominent U wave, T wave inversion, prolonged PR |
| **Hypocalcemia** | **Prolonged ST segment** | Increased QT interval |

---

### 🧠 **Mnemonic for Quick Recall**
To remember the primary differences between ST vertical shifts in coronary artery disease:
**"ELEVATOR to the INFARCT, DEPRESSION from ISCHEMIA"**
*   **ST ELEVATION** = **E**mergency / Full thickness **Infarction** (AMI).
*   **ST DEPRESSION** = **D**ecreased oxygen / **Ischemia** (or reciprocal changes).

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
