---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 243
---

# Voltage and Time Calibration of the ECG

#### General Features of ECG Paper
The electrocardiogram is typically recorded on a standard grid (graph paper) with vertical and horizontal lines spaced exactly **1 mm apart**. This continuous grid allows clinicians to accurately measure the duration and amplitude of cardiac electrical events.
*   The lines create a matrix of **small squares** (1 mm × 1 mm) and **large squares** (5 mm × 5 mm). 
*   Every fifth line is printed heavier (thicker) to quickly denote the borders of the large squares.
*   **Axes**:
    *   **Horizontal axis**: Represents **Time**.
    *   **Vertical axis**: Represents **Amplitude** or **Voltage**.
    *   Upward deflections represent electrical positivity, while downward deflections represent electrical negativity.

> [!warning] Diagram Alert
> standard ECG graph paper displaying 1 mm small squares and 5 mm large squares with their corresponding time and voltage values labeled on the axes

#### Time Calibration (Horizontal Axis)
The standard recording speed for a conventional ECG machine is **25 millimeters per second (25 mm/s)**. Because the paper moves at this constant velocity, the horizontal distance directly correlates to specific time intervals:

*   **1 small square** (1 mm) = $1 \div 25$ seconds = **0.04 seconds**.
*   **1 large square** (5 mm) = $5 \times 0.04$ seconds = **0.20 seconds**.
*   **5 large squares** (25 mm) = $5 \times 0.20$ seconds = **1.0 second**.

| Unit on Horizontal Axis | Physical Length | Equivalent Time |
| :--- | :--- | :--- |
| **Small square** | 1 mm | 0.04 seconds |
| **Large square** | 5 mm | 0.20 seconds |
| **5 Large squares** | 25 mm | 1.00 second |

#### Voltage Calibration (Vertical Axis)
Standard ECG recordings are calibrated so that a specific vertical deflection correlates exactly to the electrical output of the myocardium. The universal calibration standard dictates that a **1 millivolt (mV)** signal produces a vertical deflection of **10 mm** (which spans 10 small squares or 2 large squares).

*   **1 small square** (1 mm) = **0.1 mV**.
*   **1 large square** (5 mm) = **0.5 mV**.
*   **2 large squares** (10 mm) = **1.0 mV**.

| Unit on Vertical Axis | Physical Height | Equivalent Voltage |
| :--- | :--- | :--- |
| **Small square** | 1 mm | 0.1 mV |
| **Large square** | 5 mm | 0.5 mV |
| **2 Large squares** | 10 mm | 1.0 mV |

#### Normal Voltages of ECG Waves
The recorded voltage depends heavily on the placement of the electrodes relative to the [[heart]] and the mass of the active [[cardiac muscle]]. 
*   **[[P wave]]**: Represents atrial depolarization. Normal amplitude is between **0.1 and 0.3 mV** (1 to 3 small squares).
*   **QRS complex**: Represents ventricular depolarization. When recorded from standard limb leads, it typically ranges from **1.0 to 1.5 mV** (measured from the peak of the [[R wave]] to the bottom of the [[S wave]]). *Note: When utilizing [[chest leads]] placed directly over the heart, the QRS voltage can be significantly higher, reaching 3 to 4 mV*.
*   **[[T wave]]**: Represents ventricular repolarization. Normal amplitude is between **0.2 and 0.3 mV** (2 to 3 small squares).

> **Mnemonic for ECG Axes:**
> **"H**orizontal = **H**ours (Time), **V**ertical = **V**oltage." 
> *Alternatively, remember:* **"Time marches ON (Horizontal), Voltage leaps UP (Vertical)."**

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
