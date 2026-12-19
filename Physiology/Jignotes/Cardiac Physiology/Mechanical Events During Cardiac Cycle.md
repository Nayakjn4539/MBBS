---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 160
---

# Mechanical Events During Cardiac Cycle

### Overview of the Cardiac Cycle
The Cardiac Cycle is defined as the succession of coordinated electrical and mechanical events that take place from the beginning of one heartbeat to the next. Assuming a normal resting Heart Rate of 75 beats per minute, the total duration of one complete cycle is 0.8 seconds. 

> [!warning] Diagram Alert
> visual representation of the wiggers diagram showing pressure volume and heart sound changes mapped to electrocardiogram phases

### Duration of Cardiac Cycle Phases
The cycle is divided into atrial and ventricular events, which occur concurrently but have different durations of contraction (systole) and relaxation (diastole).

| Phase Type | Systole (Contraction) | Diastole (Relaxation) | Total Duration |
| :--- | :--- | :--- | :--- |
| **[[Atrial Cycle]]** | 0.1 seconds | 0.7 seconds | 0.8 seconds |
| **[[Ventricular Cycle]]** | 0.3 seconds | 0.5 seconds | 0.8 seconds |

*(Note: During exercise, the duration of the Cardiac Cycle decreases, with the reduction in diastole being much more prominent than the reduction in systole.)*

---

### Sequential Mechanical Events of the Cardiac Cycle

To easily remember the sequential mechanical phases, you can use the following funny mnemonic:
**"Always Investigate Rare Snakes In Rain Drops"**
*   **A**lways: **Atrial Systole**
*   **I**nvestigate: **Isovolumetric Contraction**
*   **R**are: **Rapid Ejection Phase**
*   **S**nakes: **Slow Ejection Phase**
*   **I**n: **Isovolumetric Relaxation**
*   **R**ain: **Rapid Filling Phase**
*   **D**rops: **Diastasis**

#### 1. Atrial Systole (0.1 sec)
*   Also serves as the last rapid filling phase of the ventricles.
*   Prior to this phase, about 80% of [[Blood Volume Measurement|blood volume]] flows passively from the atria into the ventricles through the open Atrioventricular valves (AV valves).
*   The atrial contraction (often called the "atrial kick") actively pumps the remaining 20% of blood into the ventricles.
*   **Clinical Correlation:** This phase coincides with the 'a' wave of the [[Jugular Venous Pulse]] (JVP) and generates the Fourth Heart Sound (S4) in pathological states (e.g., stiff ventricle).

#### 2. Isovolumetric Contraction (~0.05 sec)
*   Marks the exact beginning of Ventricular Systole.
*   The abrupt rise in ventricular pressure causes the Atrioventricular valves (mitral and tricuspid) to snap shut. This closure produces the First Heart Sound (S1).
*   The Semilunar valves (aortic and pulmonary) are already closed.
*   Because all valves are closed, the ventricle contracts as a completely closed chamber. Muscle tension increases drastically, but muscle fiber length and chamber volume remain unchanged (isovolumetric).
*   Left ventricular pressure rapidly shoots up to exceed the aortic diastolic pressure (80 mmHg).

#### 3. Rapid Ejection Phase
*   Once intraventricular pressure exceeds the pressure in the aorta (80 mmHg) and pulmonary artery (8 mmHg), the Semilunar valves are forced open.
*   Blood rushes rapidly out of the ventricles into the great arteries.
*   Ventricular pressure continues to rise, reaching a systolic peak of approximately 120 mmHg in the left ventricle and 25 mmHg in the right ventricle.

#### 4. Slow Ejection Phase (Reduced Ejection Phase)
*   As the ventricular muscle begins to repolarize and relax, the rate of blood ejection significantly slows down.
*   Blood continues to exit the ventricles primarily due to kinetic energy (momentum), even as ventricular pressure falls slightly below aortic pressure.

#### 5. Isovolumetric Relaxation (~0.05 sec)
*   Marks the beginning of Ventricular Diastole.
*   As ventricular pressure drops drastically, blood in the aorta and pulmonary artery attempts to flow backward, catching the cusps of the Semilunar valves and snapping them shut. This produces the Second Heart Sound (S2).
*   The Atrioventricular valves remain closed.
*   The ventricles relax as closed chambers. Tension falls rapidly, but the remaining blood volume remains strictly constant.

#### 6. Rapid Filling Phase
*   When ventricular pressure drops below atrial pressure, the Atrioventricular valves open.
*   Blood that has accumulated in the atria during ventricular systole rushes down into the relaxing ventricles.
*   This rapid inflow of blood can produce the Third Heart Sound (S3), which can be normal in children and athletes but is often a sign of [[Heart Failure]] or volume overload in adults.

#### 7. Diastasis (Slow Filling Phase)
*   The final period of Ventricular Diastole before the atria contract again.
*   Blood returning from the pulmonary veins and venae cavae flows straight through the atria into the ventricles at a slow, steady rate. 

---

### Key Ventricular Volumes and Capacities

Understanding the mechanical events requires mastery of specific volumetric measurements of the ventricles functioning as a pump.

| Volumetric Parameter | Definition | Normal Range (Adult) |
| :--- | :--- | :--- |
| **End-Diastolic Volume (EDV)** | The volume of blood in each ventricle at the very end of diastole (maximum capacity before contraction). | 110 - 130 ml |
| **End-Systolic Volume (ESV)** | The volume of blood remaining in each ventricle at the end of systole (what is left behind). | 40 - 60 ml |
| **Stroke Volume (SV)** | The total volume of blood ejected by each ventricle per beat. Calculated as **EDV - ESV**. | 50 - 70 ml |
| **Ejection Fraction (EF)** | The percentage of End-Diastolic Volume that is ejected with each beat. Calculated as **(SV / EDV) × 100**. | 50 - 65% |

*Clinical Note:* Ejection Fraction is a vital clinical index used to assess left ventricular contractility. An EF dropping below 40% is highly indicative of systolic Heart Failure.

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
