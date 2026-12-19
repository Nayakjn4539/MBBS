---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 235
---

# Characteristics of the Normal Electrocardiogram

### Characteristics of the Normal Electrocardiogram (ECG)

An Electrocardiogram (ECG or EKG) is the graphic recording of the electrical activities of the heart, obtained by placing electrodes on the surface of the body. It represents the algebraic sum of the [[Action Potential|action potentials]] of individual cardiac muscle fibers as they depolarize and repolarize during the cardiac cycle.

> [!warning] Diagram Alert
> normal electrocardiogram waveform showing P wave QRS complex T wave and intervals

#### ECG Paper Calibration and Display
The electrical activity is recorded on a specialized heat-sensitive graph paper moving at a standard speed.
*   **Speed:** The standard recording speed is **25 mm/s**.
*   **Horizontal Axis (Time):**
    *   1 small square (1 mm) = **0.04 seconds**.
    *   1 large square (5 mm) = **0.20 seconds**.
*   **Vertical Axis (Amplitude/Voltage):**
    *   10 small squares (10 mm) = **1.0 millivolt (mV)**.
    *   1 small square (1 mm) = **0.1 mV**.

---

### Waves of the Normal ECG

The normal ECG tracing consists of specific waves that represent the sequential electrical events of the cardiac cycle.

#### 1. [[P Wave]]
*   **Physiological Basis:** Represents atrial depolarization initiated by the sinoatrial node (SA node).
*   **Characteristics:** It is a small, smooth, rounded upward (positive) deflection in most leads (especially Lead II).
*   **Duration:** Normally less than **0.10 to 0.12 seconds** (about 2.5 small squares).
*   **Amplitude:** 0.1 to 0.3 mV.
*   *Note:* Atrial repolarization is normally masked by the much larger QRS complex and is not seen on a standard ECG.

#### 2. QRS Complex
*   **Physiological Basis:** Represents ventricular depolarization.
*   **Components:** 
    *   **[[Q wave]]**: Initial negative deflection representing septal depolarization (left to right).
    *   **[[R wave]]**: First positive deflection representing the depolarization of the major ventricular muscle mass.
    *   **[[S wave]]**: Negative deflection following the R wave, representing the depolarization of the basal regions of the ventricles.
*   **Duration:** Normally **0.06 to 0.10 seconds**. Prolongation indicates conduction defects like bundle branch block.
*   **Amplitude:** Highly variable depending on the lead, but typically ranges from **1.0 to 1.5 mV** in standard limb leads.

#### 3. [[T Wave]]
*   **Physiological Basis:** Represents ventricular repolarization.
*   **Characteristics:** Typically a broad, asymmetrical positive deflection following the QRS complex. It is positive because repolarization progresses from the epicardium to the endocardium (opposite to the direction of depolarization).
*   **Duration:** ~0.16 seconds.
*   **Amplitude:** 0.2 to 0.3 mV.

#### 4. [[U Wave]] (Inconsistent)
*   **Physiological Basis:** Believed to represent the slow repolarization of the papillary muscles or Purkinje fibers.
*   **Characteristics:** A small positive wave following the T wave. Commonly seen in [[hypokalemia]].

---

### ECG Intervals and Segments

Intervals include at least one wave and a connecting straight line, whereas segments represent only the isoelectric straight line between waves.

| Component | Definition & Measurement | Physiological Significance | Normal Duration |
| :--- | :--- | :--- | :--- |
| **[[PR Interval]]** | From the beginning of the P wave to the beginning of the QRS complex. | Represents the **atrioventricular conduction time** (time taken for the impulse to travel from the atria, through the AV node, to the ventricles). | **0.12 – 0.20 seconds** (3 to 5 small squares). |
| **[[PR Segment]]** | From the end of the P wave to the start of the QRS complex. | Purely represents the **[[AV nodal delay]]**, essential for allowing ventricular filling before contraction. | ~0.08 seconds. |
| **[[QT Interval]]** | From the beginning of the QRS complex to the end of the T wave. | Represents the total duration of **ventricular electrical activity** (depolarization and repolarization). | **0.35 – 0.43 seconds** (varies with heart rate). |
| **[[ST Segment]]** | From the end of the S wave (J point) to the beginning of the T wave. | Represents the **plateau phase** (Phase 2) of the [[ventricular action potential]]. Normally isoelectric. | ~0.08 to 0.12 seconds. |
| **RR Interval** | The time between the peaks of two successive R waves. | Determines the duration of one complete cardiac cycle. Used to calculate the heart rate. | **0.8 seconds** (at a heart rate of 75 beats/min). |

> [!warning] Diagram Alert
> table comparing action potential phases of cardiac muscle with corresponding ecg waves

---

### Determination of Heart Rate from ECG

The heart rate can be rapidly calculated using the RR interval:

1.  **Rule of 300 (for regular rhythms):** 
    *   Heart Rate = 300 ÷ (Number of large squares between successive R waves).
2.  **Rule of 1500 (for more precise measurement):**
    *   Heart Rate = 1500 ÷ (Number of small squares between successive R waves).
3.  **For irregular rhythms:**
    *   Count the number of R waves in a 6-second strip (30 large squares) and multiply by 10.

> **Mnemonic for quick HR estimation (Rule of 300):**
> Memorize the sequence based on the number of large boxes between R waves:
> **300 - 150 - 100 - 75 - 60 - 50**
> *(1 box = 300 bpm, 2 boxes = 150 bpm, 3 boxes = 100 bpm, etc.)*

---

### Systematic Interpretation of the Normal ECG

A clinical reading of an ECG requires a stepwise approach to ensure all characteristics meet normal parameters:
1.  **Rate:** Normally 60–100 beats/min (determined via RR interval).
2.  **Rhythm:** Assess if the rhythm is a normal sinus rhythm (every P wave is followed by a QRS complex, and the P wave is upright in leads I, II, and aVF).
3.  **Axis:** The normal mean QRS axis falls between **-30° and +110°**.
4.  **Hypertrophy:** Look for abnormal QRS voltages (e.g., tall R waves in left precordial leads indicating left ventricular hypertrophy).
5.  **Infarction/Ischemia:** Examine the ST segment (for elevation/depression) and T wave (for inversion) to rule out myocardial ischemia or [[Myocardial Infarction)|myocardial infarction]].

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
