---
status: pending
tags: []
subject: Physiology
topic: Pulmonary Function Tests
up: 599
---

# Peak Expiratory Flow Rate

### Peak Expiratory Flow Rate (PEFR)

**Definition**
The Peak Expiratory Flow Rate (PEFR) is the maximum velocity or rate at which air can be forcefully and maximally expired from the lungs after a full inspiration. 

**Normal Values**
| Parameter | Normal Range |
| :--- | :--- |
| **Liters per minute (L/min)** | 400 – 600 L/min |
| **Liters per second (L/s)** | 6 – 10 L/s |

*(Mnemonic: **"PEFR is 4 to 6, for your airway fix!"** -> 400 to 600 L/min)*

**Measurement Instruments & Techniques**
*   **Wright's peak expiratory flow meter:** A simple, portable hand-held device. The patient blows forcefully into the mouthpiece, and the PEFR is read directly from the dial of the meter.
*   **Flow-volume loop:** During clinical [[spirometry]], PEFR is represented by the maximal expiratory flow rate achieved during the forced expiratory maneuver. It appears as the highest point (peak) on the expiratory limb of the [[flow-volume curve]]. 

> [!warning] Diagram Alert
> A typical flow-volume loop graph displaying exhaled volume on the x-axis and flow rate on the y-axis with a clear arrow pointing to the highest peak on the expiratory curve labeled as Peak Expiratory Flow Rate PEFR

**Physiological and Clinical Significance**
*   **Airway Patency:** PEFR primarily serves as a rapid and reliable index of the patency of the large airways. 
*   **Muscle Strength:** It reflects the physical strength and contractile force of the [[respiratory muscles]], specifically the expiratory muscles.
*   **Effort Dependence:** The initial peak of a forced expiration (where PEFR is recorded) is highly dependent on patient effort. 
*   **Disease Monitoring:** It is widely used to monitor the progression and response to therapy in [[obstructive lung diseases]], particularly [[bronchial asthma]], where bronchoconstriction significantly reduces the maximum achievable expiratory flow.
*   **Comparison with MMEFR:** While PEFR is an excellent marker for large airways, the Maximum Mid-expiratory Flow Rate (MMEFR or FEF25-75%) is considered a more sensitive indicator for detecting early airflow obstruction in the small airways.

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
