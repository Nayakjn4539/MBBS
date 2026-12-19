---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 164
---
# Ventricular Pressure and Volume changes during Cardiac Cycle

### Overview of Ventricular Phases
The cardiac cycle consists of electrical and mechanical events that repeat with every heartbeat. For a normal heart rate of 75 beats/min, one complete cycle lasts exactly 0.8 seconds. It is divided into two primary ventricular phases:
*   **Ventricular Systole** (0.3 seconds): The period of ventricular contraction and blood ejection.
*   **Ventricular Diastole** (0.5 seconds): The period of ventricular relaxation and filling.

### Ventricular Pressure Changes
During the cardiac cycle, the pressures within the ventricles fluctuate dramatically to ensure the unidirectional flow of blood. 

| Phase | Duration | Left Ventricular Pressure | Right Ventricular Pressure | Valve Status |
| :--- | :--- | :--- | :--- | :--- |
| **Isovolumetric Contraction** | 0.05 s | Drastically rises from ~0 to >80 mm Hg | Rises from ~0 to >8 mm Hg | All valves closed |
| **Rapid Ejection Phase** | 0.10 s | Peaks at ~120 mm Hg | Peaks at ~25 mm Hg | Semilunar valves open |
| **Slow Ejection Phase** | 0.15 s | Falls slightly below the peak | Falls slightly below the peak | Semilunar valves open |
| **Isovolumetric Relaxation** | ~0.05 s | Rapidly falls to near 0 mm Hg | Rapidly falls to near 0 mm Hg | All valves closed |
| **Ventricular Filling** | ~0.45 s | Remains near 0, with a slight rise during atrial systole | Remains near 0, slight rise | Atrioventricular valves open |

### Ventricular Volume Changes
Volume changes are directly tied to the opening and closing of valves, facilitating the filling and emptying of the heart chambers.

| Phase | Volume Status | Value / Description |
| :--- | :--- | :--- |
| **Ventricular Filling** | Increases | Fills from End-Systolic Volume up to End-Diastolic Volume (110–130 ml). The last 20% of filling is actively contributed by atria as primer pumps. |
| **Isovolumetric Contraction** | Constant | Remains exactly at End-Diastolic Volume while tension builds. |
| **Ventricular Ejection** | Decreases | Expels the Stroke Volume (50–70 ml). 70% is ejected in the rapid phase, 30% in the slow phase. |
| **Isovolumetric Relaxation** | Constant | Remains exactly at End-Systolic Volume (40–60 ml) as the muscle relaxes. |

### The Pressure-Volume Loop
The pressure-volume loop is a highly informative alternate method of representing the cardiac cycle. The Y-axis represents Left Ventricular Pressure and the X-axis represents Left Ventricular Volume. The area enclosed by the loop represents the Stroke Work done by the heart.

> [!warning] Diagram Alert
> Pressure-Volume Loop of the Left Ventricle showing the 4 phases of the cardiac cycle, valve opening and closing points on the corners, and the stroke work area enclosed within the loop

#### Phases of the Pressure-Volume Loop:
1. **Phase I: Ventricular Filling**
   *   **Start**: Mitral valve opens. Volume is at End-Systolic Volume. Pressure is near 0 mm Hg.
   *   **Process**: Volume increases horizontally along the X-axis as blood flows passively from the atrium into the ventricle. The diastolic pressure rises only slightly (to ~5-7 mm Hg).
   *   **End**: Volume reaches End-Diastolic Volume. The mitral valve closes.
2. **Phase II: Isovolumetric Contraction**
   *   **Start**: Mitral valve closes.
   *   **Process**: The ventricle contracts with all valves closed. Volume remains completely constant (vertical line upwards), while pressure rises steeply to equal the pressure in the aorta (~80 mm Hg).
   *   **End**: Aortic valve opens.
3. **Phase III: Ventricular Ejection**
   *   **Start**: Aortic valve opens.
   *   **Process**: Blood is ejected into the aorta. Volume decreases leftward along the X-axis by an amount equal to the Stroke Volume. Pressure peaks at ~120 mm Hg and then begins to decline.
   *   **End**: Aortic valve closes (creating the dicrotic notch). Volume is now back at End-Systolic Volume.
4. **Phase IV: Isovolumetric Relaxation**
   *   **Start**: Aortic valve closes.
   *   **Process**: The ventricle relaxes with all valves closed. Volume remains completely constant (vertical line downwards). Pressure falls rapidly back to near 0 mm Hg.
   *   **End**: Mitral valve opens, restarting the cycle.

*Mnemonic to remember the sequence of valve events at the 4 corners of the PV loop (starting from bottom-right and moving counter-clockwise):*
**M**itral closes $\rightarrow$ **A**ortic opens $\rightarrow$ **A**ortic closes $\rightarrow$ **M**itral opens
**M**y **A**unt **A**lways **M**oans

### Key Clinical Parameters
*   **End-Diastolic Volume (EDV)**: The volume of blood in the ventricle at the very end of diastole (initial length of the muscle fiber). Normal range: **110–130 ml**.
*   **End-Systolic Volume (ESV)**: The volume of blood remaining in the ventricle at the very end of systole. Normal range: **40–60 ml**. Calculated as *EDV - SV*.
*   **Stroke Volume (SV)**: The volume of blood ejected from the ventricle per beat. Normal range: **50–70 ml**. Calculated as *EDV - ESV*.
*   **Ejection Fraction (EF)**: The percentage of EDV that is ejected with each beat. It serves as a vital clinical index for left ventricular contractility. It is notably decreased in cardiac failure.
    *   **Formula**: $\frac{SV}{EDV} \times 100$
    *   **Normal range**: **50–65%**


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
