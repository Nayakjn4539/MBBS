---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 203
---

# MAG3 Scan

# MAG3 Scan (Mercaptoacetyl Triglycine-3)

The **Tc99m-MAG3** scan is a specialized nuclear medicine radionuclide renogram used primarily to evaluate the distribution of functional renal tissue and the dynamics of renal excretion and drainage. It provides vital functional information and is particularly useful in distinguishing mechanical obstruction from non-obstructive causes of renal collecting system dilatation.

## Abnormal Radionuclide Renogram (MAG3) Phases & Pathologies

The evaluation of an abnormal MAG3 renogram is categorized into three distinct functional phases: **Uptake**, **Excretion**, and **Drainage**. Abnormalities in each phase point to specific hemodynamic, parenchymal, or structural deficits in the genitourinary system.

### 1. Delayed Tracer Uptake
This indicates a defect in the initial vascular delivery of the radiotracer to the kidneys or an impairment in the extraction of the tracer by the renal parenchyma. 
*   **Renal artery stenosis:** Reduced blood flow limits tracer delivery.
*   **Poor renal function:** Damaged parenchyma cannot effectively extract the tracer from the bloodstream.
*   **Dehydration:** Extremely critical to note, *particularly in children*, as volume depletion mimics poor renal function and reduces flow.
*   **Renal tubular acidosis:** Impaired tubular handling of the tracer.
*   **Renal transplant rejection:** Vascular and parenchymal compromise limits the graft's ability to uptake the tracer.

*Mnemonic for Delayed Uptake:* ***P***oor ***D***ehydrated ***R***enal ***T***ransplants ***A***re ***S***low
(***P***oor renal function, ***D***ehydration, ***R***enal ***T***ransplant rejection, ***A***cidosis (tubular), ***A***rtery ***S***tenosis)

### 2. Delayed Excretion
This reflects a prolonged transit of the radiotracer through the renal parenchyma before it empties into the collecting system.
*   **All causes of delayed uptake:** If the tracer enters the kidney slowly, the overall excretion timeline is inherently delayed.
*   **Nephritis:** Active inflammation within the kidney parenchyma slows transit time.
*   **Obstruction:** Creates mechanical back-pressure that delays excretion (this finding will strictly present *together* with delayed drainage).

### 3. Delayed Drainage
This finding highlights an impairment in the clearance of the radiotracer from the renal collecting system down into the bladder.
*   **Obstruction:** Includes hard anatomic blockages such as Pelviureteric Junction (PUJ) obstruction and ureteric obstruction.
*   **Baggy renal pelvis:** A dilated, flaccid, but non-obstructed pelvis where tracer pools due to volume rather than blockage. *Explanation:* Unlike a true obstruction, a baggy pelvis characteristically drains effectively when the patient's posture is changed or a diuretic is administered.
*   **Nephritis:** Severe inflammation can alter normal peristaltic drainage dynamics.
*   **Megaureter:** A massively dilated ureter leads to significant pooling and delayed transit of the tracer into the urinary bladder.

## Summary of Abnormal MAG3 Findings

| Phase of Renogram | Clinical Significance | Etiologies & Causes |
|---|---|---|
| **Delayed Tracer Uptake** | Impaired renal blood flow or parenchymal extraction | • Renal artery stenosis<br>• Poor renal function<br>• Dehydration (particularly children)<br>• Renal tubular acidosis<br>• Renal transplant rejection |
| **Delayed Excretion** | Prolonged transit through the renal parenchyma | • All causes of delayed uptake<br>• Nephritis<br>• Obstruction (will present alongside delayed drainage) |
| **Delayed Drainage** | Impaired clearance from the collecting system into the bladder | • Obstruction (PUJ and ureteric)<br>• Baggy renal pelvis (improves with posture or diuretics)<br>• Nephritis<br>• Megaureter |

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
