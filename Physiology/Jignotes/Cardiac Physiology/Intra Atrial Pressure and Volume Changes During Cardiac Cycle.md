---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 162
---

# Intra Atrial Pressure and Volume Changes During Cardiac Cycle

### Phases of the [[Atrial Cycle]] and Volume Changes

The cardiac cycle consists of coordinated electrical and mechanical events taking place over approximately 0.8 seconds (assuming a normal heart rate of 75 beats/min). The atrial cycle is composed of two main phases that govern pressure and volume changes within the atria:

*   **Atrial Systole (0.1 sec):** Prior to this active contraction phase, 80% of the blood flows passively from the atria into the ventricles through the open AV valves. When both atria contract, they act as primer pumps to actively squeeze the remaining 20% of the [[Blood Volume Measurement|blood volume]] into the ventricles. This active ejection coincides with the last rapid filling phase of ventricular diastole and can produce the fourth heart sound (HS4).
*   **Atrial Diastole (0.7 sec):** Both atria relax during this period. There is a gradual filling of the atria due to continuous [[venous return]] from the vena cavae and pulmonary veins, which steadily increases the intra-atrial volume and pressure. 

> [!warning] Diagram Alert
> Wiggers diagram showing left atrial pressure, left ventricular pressure, and left ventricular volume superimposed on an ECG tracing over the 0.8 second cardiac cycle

### Intra-Atrial Pressure Changes / [[Jugular Venous Pulse]] (JVP)

Changes in right atrial pressure (RAP) are routinely evaluated in clinical practice by observing the jugular venous pulse (JVP). The normal pressure generated during atrial systole ranges from 0-5 mm Hg in the right atrium and 2-8 mm Hg in the left atrium. 

The pressure waveform recorded in the atria and the jugular veins consists of three positive waves (**a**, **c**, and **v**) and two negative descents (**x** and **y**). 

**Mnemonic for JVP Waves:**
*   **a** wave = **A**trial contraction 
*   **c** wave = **C**usps bulge into the atrium
*   **x** descent = a**X**ial pull of the AV ring
*   **v** wave = **V**enous filling (volume accumulation)
*   **y** descent = **Y**ields blood to the ventricles

#### Analysis of Pressure Waves

| Wave / Descent | Phase of Cardiac Cycle | Hemodynamic Cause |
| :--- | :--- | :--- |
| **First Positive 'a' wave** | Atrial systole | As the atrium contracts, it squeezes blood into the ventricle, causing a transient ↑ in intra-atrial pressure. |
| **Second Positive 'c' wave** | Onset of ventricular systole | Isovolumetric contraction forces the tricuspid valve (and mitral valve) to bulge backward into the atria, causing a slight ↑ in pressure. |
| **First Negative 'x' descent** | Ventricular ejection | During the rapid ejection phase, the contracting ventricles pull the AV ring downward, causing a rapid fall in atrial pressure. |
| **Third Positive 'v' wave** | Atrial diastole | With the AV valves closed, continuous venous return accumulates in the atria, causing a gradual ↑ in pressure. |
| **Second Negative 'y' descent** | Ventricular diastole | The AV valves open, and the accumulated blood rapidly empties from the atria into the ventricles, causing a sharp pressure drop. |

### Applied Clinical Physiology: Abnormalities of the JVP Waveform

Pathological alterations in the heart structurally or electrically manifest as distinct changes in the atrial pressure waveforms:

*   **Elevated Right Atrial Pressure (↑ RAP):** Seen globally in [[Heart failure|congestive heart failure]], superior vena cava obstruction, and [[tricuspid regurgitation]].
*   **Prominent 'a' wave:** Occurs when the atrium contracts against increased resistance, such as in tricuspid stenosis or [[pulmonary stenosis]].
*   **Absent 'a' wave:** A hallmark sign of [[atrial fibrillation]], where coordinated atrial systole is lost.
*   **Cannon / Giant 'a' wave:** Seen in complete heart block (Third-degree AV block) when the atrium independently contracts against a closed tricuspid valve during ventricular systole.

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
