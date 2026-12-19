---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 171
---

# Important Volumes

### Important Volumes in Cardiac Physiology

The mechanical function of the [[heart]] as a central pump is quantified through several critical volume measurements evaluated during the cardiac cycle. These measurements are primarily used to assess ventricular function and overall myocardial performance.

#### 1. End-Diastolic Volume (EDV)
*   **Definition:** The volume of blood that accumulates in each ventricle at the end of diastole (the resting and filling phase), right before the onset of ventricular systole.
*   **Normal Value:** Normally ranges from **110 to 140 mL** in an average adult.
*   **Physiological Significance:** EDV dictates the preload on the heart. It determines the initial resting length of the cardiac muscle fibers before contraction, which directly dictates the force of contraction according to the Frank-Starling mechanism.

#### 2. End-Systolic Volume (ESV)
*   **Definition:** The volume of blood remaining in each ventricle at the end of systole (the contraction phase) after blood has been ejected into the great vessels.
*   **Normal Value:** Normally ranges from **40 to 60 mL**.
*   **Physiological Significance:** ESV serves as an indicator of the adequacy of myocardial emptying and ventricular contractility. 

#### 3. Stroke Volume (SV)
*   **Definition:** The amount of blood ejected by each ventricle per individual heartbeat.
*   **Formula:** It is calculated as the difference between the maximum filled volume and the volume left behind:
    **SV = End-Diastolic Volume (EDV) - End-Systolic Volume (ESV)**
*   **Normal Value:** Normally ranges from **50 to 80 mL/beat** (typically averaging ~70 mL at rest).
*   **Clinical Importance:** It is a primary determinant of [[cardiac output]] (the volume of blood pumped per minute). 
    *   *Cardiac Output = Stroke Volume x Heart Rate*.

#### 4. Ejection Fraction (EF)
*   **Definition:** The percentage or fraction of the End-Diastolic Volume (EDV) that is successfully ejected with each heartbeat.
*   **Formula:** 
    **EF = (SV / EDV) × 100**
*   **Normal Value:** Normally ranges from **50% to 70%** (averaging ~60-65%).
*   **Clinical Importance:** EF is one of the most valuable clinical indices of left ventricular contractility and overall myocardial performance.
    *   **Systolic Heart Failure:** Also termed Heart Failure with Reduced Ejection Fraction (HFrEF), characterized by an EF below 40% due to weakened ventricular contraction.
    *   **Diastolic Heart Failure:** Also termed Heart Failure with Preserved Ejection Fraction (HFpEF), where EF remains normal (50-70%) despite weakened pumping capacity, typically due to stiffened ventricles that impair proper filling (reduced EDV).

---

### Summary of Cardiac Volumes

| Parameter | Description | Formula | Normal Adult Range |
|---|---|---|---|
| **End-Diastolic Volume (EDV)** | Max volume at end of filling | - | 110 - 140 mL |
| **End-Systolic Volume (ESV)** | Volume remaining after ejection | EDV - SV | 40 - 60 mL |
| **Stroke Volume (SV)** | Volume ejected per beat | EDV - ESV | 50 - 80 mL |
| **Ejection Fraction (EF)** | Percentage of EDV ejected | (SV / EDV) × 100 | 50% - 70% |

---

**Mnemonic to remember the Stroke Volume equation:**
*“**E**very **D**ragon **V**ampire **S**ucks **V**olume, **E**xcept **S**ome **V**ampires!”*
(**EDV** - **SV** = **ESV**  *or*  **SV** = **EDV** - **ESV**)

> [!warning] Diagram Alert
> Left ventricular pressure-volume loop illustrating the phases of the cardiac cycle, specifically marking the points that represent End-Diastolic Volume (EDV), End-Systolic Volume (ESV), and the width of the loop representing Stroke Volume (SV)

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
