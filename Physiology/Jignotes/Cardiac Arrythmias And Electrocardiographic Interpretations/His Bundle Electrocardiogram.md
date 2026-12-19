---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 285
---

# His Bundle Electrocardiogram

### His Bundle Electrogram (HBE)

The His Bundle Electrogram is a specialized intracardiac recording of the electrical activities of the Bundle of His and adjacent conducting structures. It is recorded simultaneously with a standard surface electrocardiogram (usually Lead II ECG) plotted on the same time scale to precisely evaluate the conduction system of the heart.

#### Clinical Procedure
*   A special cardiac catheter containing a recording electrode at its tip is introduced through an arm vein (or other peripheral vein).
*   It is advanced into the right atrium and positioned close to the tricuspid valve.
*   This positioning allows direct recording of the electrical events in the AV node, the Bundle of His, and the Purkinje system. 

> [!warning] Diagram Alert
> diagram showing a standard lead II ECG superimposed over a His bundle electrogram tracing highlighting the A, H, and V deflections and the PA, AH, and HV intervals

#### Deflections of the His Bundle Electrogram
The intracardiac recording captures three primary local electrical deflections:

| Deflection | Represents |
| :--- | :--- |
| **A deflection** | Activation of the AV node (and low atrial tissue). |
| **H deflection** | Transmission of the electrical impulse through the Bundle of His. |
| **V deflection** | Ventricular depolarization (activation of the ventricular myocardium). |

#### HBE Intervals and Their Significance
By comparing the deflections on the HBE with the standard surface ECG, three vital intervals are obtained. These intervals isolate the exact transit times across different regions of the cardiac conduction system.

| Interval | Measurement Boundaries | Physiological Representation | Normal Duration |
| :--- | :--- | :--- | :--- |
| **PA Interval** | From the beginning of the [[P wave]] (on surface ECG) to the downward deflection of the **A wave** (on HBE). | Conduction time from the SA node to the AV node (intra-atrial conduction). | ~27 ms |
| **AH Interval** | From the downward deflection of the **A wave** to the downward deflection of the **H wave**. | Conduction time across the AV node. | ~92 ms |
| **HV Interval** | From the downward deflection of the **H wave** to the beginning of the QRS complex (on surface ECG) or **V wave**. | Conduction time through the His-Purkinje system. | ~43 ms |

**Mnemonic to remember the sequence of intervals:**
**P**lease **A**lways **H**ave **V**alues!
*   **P** to **A**: **P**acemaker (SA node) to **A**trium/AV node
*   **A** to **H**: **A**V node to **H**is bundle
*   **H** to **V**: **H**is bundle to **V**entricles

#### Clinical Significance and Applied Physiology

The primary indication for utilizing a His Bundle Electrogram is to precisely map the anatomical location of a heart block that cannot be clearly deciphered by a surface ECG alone. 

*   **Delay Above the Bundle of His (AV Nodal Block):** Most cases of first-degree AV block show a prolonged **AH Interval** but a completely normal **HV Interval**. This implies the delay is isolated within the AV node, which is generally less dangerous.
*   **Delay Below the Bundle of His (His-Purkinje Block):** In higher risk patients, blocks can occur distal to the Bundle of His. This manifests as a prolonged **HV Interval**. Blocks below the bundle are highly concerning because they have a high propensity to evolve into a third-degree AV block (complete heart block), leading to [[syncope]] ([[Stokes-Adams syndrome]]) and necessitate the urgent placement of an artificial pacemaker.
*   **Diagnosis of Arrhythmias:** The HBE helps in differentiating between supraventricular and ventricular tachycardias, and assessing the functional integrity of electronic pacemaker function.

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
