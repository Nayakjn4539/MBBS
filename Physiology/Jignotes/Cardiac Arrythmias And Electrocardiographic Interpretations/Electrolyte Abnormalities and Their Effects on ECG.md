---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 284
---
# Electrolyte Abnormalities and Their Effects on ECG

### Electrolyte Abnormalities and Their Effects on Electrocardiogram (ECG)

Alterations in the concentration of extracellular [[Normal maintenance fluid and electrolyte requirements|electrolytes]], particularly [[potassium]] and [[calcium]], profoundly impact the [[resting membrane potential]] and the [[action potential]] of cardiac myocytes. These disruptions manifest as distinct, progressive changes on an electrocardiogram (ECG) and can lead to life-threatening [[cardiac arrhythmias]].

---

#### 1. [[Hyperkalemia]] (Elevated Plasma Potassium)
Hyperkalemia is a highly dangerous condition that alters the repolarization and depolarization phases of the cardiac cycle. As extracellular potassium increases, the resting membrane potential becomes less negative (depolarized). This partial depolarization inactivates fast [[Ion channels and pores|sodium channels]], which diminishes the steepness of the action potential upstroke (Phase 0), decreases conduction velocity, and reduces the amplitude and duration of the action potential. Eventually, the [[heart]] may stop in diastole.

**ECG Manifestations (Progressive):**
*   **Mild to Moderate:** The earliest sign is the appearance of tall, thin, peaked T waves.
*   **Moderate to Severe:** As levels continue to rise, the [[PR interval]] becomes prolonged, the [[ST segment]] depresses, and the QRS complex begins to widen.
*   **Extreme (approaching 10 mEq/L):** The [[P wave]] completely disappears, the QRS complex broadens significantly and merges with the [[T wave]] to form a characteristic sine wave pattern. This rapidly deteriorates into ventricular fibrillation or asystole.

> [!warning] Diagram Alert
> ECG tracing showing the progression of hyperkalemia from tall peaked T waves to a widened QRS complex and eventual sine wave pattern

*Mnemonic for Hyperkalemia:* **"Machine Machine, drop the P, wide the Q, peak the T"** (Reflects absent P waves, widened QRS, and peaked T waves).

#### 2. [[Hypokalemia]] (Decreased Plasma Potassium)
A decrease in extracellular potassium hyperpolarizes the resting membrane potential of cardiac myocytes. While it requires a larger depolarizing current to reach threshold, it paradoxically increases the risk of cardiac arrhythmias because it prolongs the duration of the action potential and repolarization.

**ECG Manifestations:**
*   Prolonged PR interval.
*   Depressed or lowered ST segment.
*   Flattened or inverted T waves.
*   Appearance of a prominent [[U wave]] (representing delayed repolarization of papillary muscles).
*   **Apparent prolonged [[QT interval]]:** If the flattened T wave and prominent U wave merge, the QT interval appears falsely prolonged. If the T and U waves remain separated, the true QT interval is typically of normal duration.

> [!warning] Diagram Alert
> ECG tracing comparing a normal complex to hypokalemia, specifically highlighting ST depression, a flattened T wave, and a prominent U wave

*Mnemonic for Hypokalemia:* **"No Pot, No T, but U remain"** (Low Potassium [Pot] = flattened T waves and prominent U waves).

#### 3. [[Hypercalcemia]] (Elevated Plasma Calcium)
High extracellular calcium levels increase the force of myocardial contraction and, in extreme cases, can cause calcium rigor. 

**ECG Manifestations:**
*   The ECG often remains largely normal.
*   When changes do occur, the hallmark sign is a shortened QT interval due to a decreased duration of ventricular repolarization.
*   Can also present with flat T waves.

#### 4. [[Hypocalcemia]] (Decreased Plasma Calcium)
A reduction in extracellular calcium delays the repolarization phase of the ventricular muscle, specifically prolonging the plateau phase (Phase 2) of the action potential.

**ECG Manifestations:**
*   Prolonged ST segment.
*   Prolonged QT interval (which is a direct result of the lengthened ST segment).

---

### Summary of Electrolyte Effects on ECG

| Electrolyte Disturbance | Hallmark ECG Changes | Associated Wave/Interval Changes |
| :--- | :--- | :--- |
| **Hyperkalemia** | Peaked T waves, Widened QRS complex | Prolonged PR interval, absent P wave, sine wave pattern |
| **Hypokalemia** | Prominent U wave, Flattened T waves | Depressed ST segment, prolonged PR interval, apparent prolonged QT interval |
| **Hypercalcemia** | Shortened QT interval | Flat T waves |
| **Hypocalcemia** | Prolonged QT interval | Prolonged ST segment |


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
