---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 173
---

# Volume-Pressure Diagram of the Left Ventricle

The volume-pressure diagram (or pressure-volume loop) graphically illustrates the changes in intraventricular pressure and ventricular volume during a single cardiac cycle. It is a vital tool for assessing ventricular performance, cardiac work output, and the effects of varying loading conditions or disease states on the left ventricle.

> [!warning] Diagram Alert
> pressure-volume loop of the left ventricle showing the four phases of the cardiac cycle, along with valve openings and closures

#### Key Cardiac Parameters
Before analyzing the loop, it is essential to define the standard values represented on the axes (Volume on the x-axis, Pressure on the y-axis):
*   **End-systolic volume (ESV):** The volume of blood remaining in the ventricle after ejection (~40-50 mL).
*   **End-diastolic volume (EDV):** The volume of blood in the ventricle at the end of filling (~110-130 mL).
*   **Stroke volume (SV):** The volume of blood ejected per beat. Calculated as **EDV - ESV** (~70 mL). The width of the loop represents the SV.
*   **Ejection fraction (EF):** The percentage of EDV ejected with each beat (SV/EDV x 100). Normally ~60-65%.

#### The Four Phases of the Cardiac Cycle

The pressure-volume loop is traced in a counter-clockwise direction and is divided into four distinct phases:

| Phase | Name | Valve Status | Volume Changes | Pressure Changes |
| :--- | :--- | :--- | :--- | :--- |
| **Phase I** | **Period of filling** | Mitral valve open <br> Aortic valve closed | Increases rapidly from ~50 mL to ~120 mL | Rises slightly (to ~5-7 mm Hg) |
| **Phase II** | **Isovolumetric contraction** | Mitral valve closed <br> Aortic valve closed | Constant at 120 mL (EDV) | Rises sharply to ~80 mm Hg |
| **Phase III** | **Period of ejection** | Mitral valve closed <br> Aortic valve open | Decreases from ~120 mL to ~50 mL | Rises to peak systolic (~120 mm Hg) then falls |
| **Phase IV** | **Isovolumetric relaxation** | Mitral valve closed <br> Aortic valve closed | Constant at 50 mL (ESV) | Drops sharply back to near 0 mm Hg |

*   **Corner 1 (Bottom Right):** Mitral valve closes (Generates S1 heart sound).
*   **Corner 2 (Top Right):** Aortic valve opens.
*   **Corner 3 (Top Left):** Aortic valve closes (Generates S2 heart sound).
*   **Corner 4 (Bottom Left):** Mitral valve opens.

> **Mnemonic:** To remember the sequence of valve events starting from the bottom right and moving counter-clockwise:
> **M**any **A**pples **A**re **M**ine
> **M**itral closes $\rightarrow$ **A**ortic opens $\rightarrow$ **A**ortic closes $\rightarrow$ **M**itral opens

#### Significance of the Loop Area
The total area enclosed by the red lines of the pressure-volume loop represents the **net external work (EW)** output of the left ventricle during one cardiac cycle. As the workload on the heart increases (e.g., during exercise), the area of the loop greatly expands.

#### Alterations in Loading Conditions and Contractility

The loop dynamically shifts in response to changes in hemodynamics and autonomic stimulation:

*   **Increased Preload (Increased venous return):** 
    *   Increases end-diastolic volume.
    *   The right side of the loop extends further to the right.
    *   Results in a wider loop, indicating an increased stroke volume via the **Frank-Starling mechanism**.
*   **Increased Afterload (Increased systemic vascular resistance):**
    *   The aortic valve opens at a higher pressure.
    *   The loop becomes taller and narrower.
    *   Stroke volume decreases, leading to a higher end-systolic volume.
*   **Increased Myocardial contractility (Sympathetic stimulation):**
    *   The top-left corner of the loop shifts upward and to the left.
    *   The ventricle can "squeeze down" to a smaller volume, decreasing end-systolic volume.
    *   Stroke volume and ejection fraction increase.

#### Clinical Applications: Pathological Shifts

Changes in the shape of the pressure-volume loop are highly diagnostic for distinguishing types of [[heart failure]]:

*   **Systolic dysfunction (e.g., [[Myocardial Infarction)|myocardial infarction]]):** 
    *   Characterized by severely reduced myocardial contractility. 
    *   The isovolumic pressure-volume curve shifts downward and to the right. 
    *   Stroke volume is significantly decreased, and end-systolic volume is pathologically increased.
*   **Diastolic dysfunction (e.g., ventricular hypertrophy):** 
    *   Characterized by a stiff, non-compliant ventricle.
    *   The diastolic pressure-volume relationship shifts upward and to the left.
    *   Ventricular filling is impaired, causing a marked increase in end-diastolic pressure for a given volume, which ultimately reduces stroke volume.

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
