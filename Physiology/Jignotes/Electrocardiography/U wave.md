---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 242
---

# U wave

### Definition & Characteristics
The **U wave** is the final positive deflection occasionally observed in an **electrocardiogram** (ECG) tracing. 
*   **Location:** It appears immediately following the **[[T wave]]** (which represents **ventricular repolarization**) and before the subsequent P wave of the next cardiac cycle.
*   **Occurrence:** It is a normal but *inconstant finding*, meaning it is not always present in a healthy individual's ECG. 
*   **Amplitude:** When present in a normal heart, it is typically very small in amplitude compared to the preceding **T wave**.

> [!warning] Diagram Alert
> Electrocardiogram tracing showing a normal cardiac cycle including the P wave, QRS complex, T wave, and the specific position of the small U wave following the T wave

### Physiological Basis (Genesis)
The exact electrophysiological origin of the **U wave** is not entirely definitively proven, but the current accepted theories include:
1.  **Repolarization of Papillary Muscles:** The most widely taught physiological basis is that it represents the slow repolarization of the **papillary muscles** within the ventricles.
2.  **Delayed Myocyte Repolarization:** It is also attributed to the delayed repolarization of a specific subpopulation of **ventricular myocytes** that have unusually long **[[Action Potential|action potentials]]** (such as Purkinje fibers or mid-myocardial M-cells), though the exact contributions to this segment remain undetermined.

### Clinical Significance & Abnormalities
While a small **U wave** can be a benign normal variant, a heavily pronounced, prominent, or inverted **U wave** is highly indicative of specific systemic or cardiac pathologies, most notably electrolyte imbalances.

*   **[[Hypokalemia]]**: A prominent or high **U wave** is a hallmark, exam-classic ECG finding for low plasma potassium levels. 
    *   **Associated ECG changes in Hypokalemia:** Alongside the prominent **U wave**, severe **hypokalemia** (e.g., plasma K+ < 2.5 mEq/L) presents with a prolonged **[[PR interval]]**, ST segment depression (low ST segment), and flat or inverted (low) T waves.

> **Mnemonic:** "**U** have low **Potassium (K)**? A prominent **U** wave shows up!"

> [!warning] Diagram Alert
> ECG tracing demonstrating the progression of hypokalemia, specifically highlighting a low T wave, depressed ST segment, and a prominent, high U wave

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
