---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 177
---


# Intrinsic Regulation of Heart Pumping: The Frank-Starling Mechanism

### Definition and Core Concept
The intrinsic ability of the heart to adapt to changing volumes of inflowing blood is known as the Frank-Starling law of the heart or the Frank-Starling Mechanism. 
*   **The Law States:** The force of contraction (or stroke volume) is directly proportional to the initial length of the muscle fiber (represented by the end-diastolic volume or EDV) within physiological limits.
*   **Alternate Terminology:** This length-dependent regulation is also formally referred to as heterometric autoregulation of the heart.

### Underlying Molecular & Cellular Mechanisms
When an extra amount of blood flows into the ventricles (increased [[venous return]]), the [[cardiac muscle]] is stretched to a greater length. This stretch triggers a more forceful contraction through two primary mechanisms:
1.  **Optimal Filament Overlap:** Stretching the cardiomyocytes brings the [[actin]] and [[myosin]] filaments to a more optimal degree of overlap. This maximizes the number of cross-bridges that can form, generating a much stronger force of contraction.
2.  **Increased Calcium Sensitivity:** The stretch-induced change in the myocardial fibers increases the sensitivity of the contractile proteins (like troponin C) to intracellular [[calcium]] (Ca++) ions, further augmenting the contractile force.

> [!warning] Diagram Alert
> Schematic showing the length-tension relationship curve of a cardiac muscle fiber, depicting the optimal overlap of actin and myosin filaments at increased end-diastolic volumes

### Sequence of Events in the Intrinsic Response
1. Increased venous return to the heart.
2. Increased ventricular filling pressure leading to an increased end-diastolic volume (increased preload).
3. Stretching of the ventricular wall and myocardial fibers.
4. Increased affinity of myofilaments for calcium and optimal actin-myosin overlap.
5. More forceful ventricular contraction.
6. Increased stroke volume and matching [[cardiac output]].

**Mnemonic to remember the Frank-Starling Law:**
> **S**tretch **V**entricles = **S**uper **V**olume! 
> (Increased Stretch/Preload directly increases **SV** - Stroke Volume).

### Physiological Significance
The Frank-Starling Mechanism is vital for normal cardiovascular homeostasis and operates without the need for external neural or hormonal input. Its major physiological roles include:
*   **Matching Output to Input:** As long as the heart is functioning normally, it acts as an automaton, immediately pumping all the blood that returns to it via the veins back into the arteries.
*   **Balancing Ventricular Outputs:** The heart consists of two pumps in series (right ventricle and left ventricle). The Frank-Starling mechanism ensures their outputs are virtually equal over time. 
    *   *Example:* If the right heart pumps more blood than the left, blood accumulates in the [[pulmonary circulation]]. This raises pulmonary venous pressure, which increases left ventricular preload. The left ventricle stretches, contracts more forcefully, and clears the excess blood, restoring balance.

### Ventricular Function Curves
The Frank-Starling mechanism is graphically represented using ventricular function curves (or cardiac output curves). These curves plot an index of preload against an index of ventricular performance.

*   **X-Axis (Preload):** Usually represented by right atrial pressure or ventricular end-diastolic pressure.
*   **Y-Axis (Performance):** Usually represented by stroke volume, stroke work, or cardiac output.

#### Factors Shifting the Ventricular Function Curve
The curve demonstrates the intrinsic response, but extrinsic factors (like [[autonomic nervous system]] activity or pathology) can shift the entire curve.

| Condition | Curve Shift | Mechanism | Examples |
| :--- | :--- | :--- | :--- |
| **Increased Myocardial Contractility** | Upward and to the Left | Ventricle performs more work at any given preload. | Sympathetic stimulation, circulating [[epinephrine]], [[digitalis]]. |
| **Decreased Myocardial Contractility** | Downward and to the Right | Ventricle performs less work at any given preload; tendency toward cardiac failure. | [[Heart failure]], [[Myocardial Infarction)\|myocardial infarction]], severe [[hypoxia]], vagal stimulation (parasympathetic). |

> [!warning] Diagram Alert
> A graph showing standard ventricular function curves with the normal curve in the middle, an upward/leftward shifted curve labeled "sympathetic stimulation", and a downward/rightward shifted curve labeled "heart failure"

### Pathophysiological Application
In conditions like congestive heart failure, the intrinsic ability of the heart is compromised. The ventricular function curves shift severely downward and to the right. To maintain a life-sustaining cardiac output, the body compensates by increasing fluid retention, drastically raising end-diastolic volume and atrial pressure to force the weakened heart up its depressed Starling curve. However, excessive stretch eventually leads to a plateau or even a descending limb of performance, resulting in [[Hemodynamic Pulmonary Edema\|pulmonary edema]] or systemic [[edema]].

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
