---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 244
---

# PR Interval

## Definition and Physiology
The PR interval is a critical component of the Electrocardiogram (ECG) that represents the time taken for an electrical stimulus to spread through the atria and pass through the atrioventricular junction to the ventricular musculature. 

Physiologically, it encompasses several sequential electrical events:
*   **Atrial depolarization**: Represented by the [[P wave]].
*   **AV node delay**: A physiological pause that allows the atria to contract and empty their blood into the ventricles before ventricular systole begins.
*   **Conduction through the Bundle of His and Purkinje fibers**: Rapid transmission of the impulse to the ventricular myocardium.

> [!warning] Diagram Alert
> diagram showing a normal ecg complex highlighting the pr interval from the beginning of the p wave to the beginning of the qrs complex

## Normal Values and Characteristics
*   **Measurement:** It is measured from the onset of the P wave to the onset of the QRS complex.
*   **Normal Duration:** **0.12 to 0.20 seconds**.
*   **ECG Grid Equivalent:** 3 to 5 small squares on standard ECG paper (where one small square equals 0.04 seconds).
*   **Heart Rate Dependence:** The duration of the PR interval is dynamic and inversely related to the heart rate. As heart rate increases, the interval shortens (e.g., averaging 0.18 seconds at 70 beats/min and decreasing to roughly 0.14 seconds at 130 beats/min).

## Clinical Significance and Abnormalities

### 1. Prolonged PR Interval (> 0.20 seconds)
A prolonged PR interval indicates a delay in conduction, typically within the AV node or the His-Purkinje system. 

**Key Conditions:**
*   **First-degree heart block**: All atrial impulses reach the ventricles, but conduction is slowed. The PR interval is consistently abnormally prolonged (>0.20 s) in every cardiac cycle.
*   **Second-degree heart block (Mobitz Type I / Wenckebach phenomenon)**: The PR interval progressively lengthens in each successive cardiac cycle until an atrial impulse fails to conduct, resulting in a "dropped" QRS complex.
*   **[[Hypokalemia]]**: Low plasma potassium levels can prolong the PR interval, alongside prominent U waves and ST segment depression. 
*   **Other Pathologies**: Rheumatic carditis, coronary artery disease, and the effect of certain medications like [[Digitalis]].

> **Mnemonic for Prolonged PR Interval Causes: "DROP"**
> *   **D**igitalis toxicity
> *   **R**heumatic carditis
> *   **O**cclusion (Coronary artery disease)
> *   **P**otassium low (Hypokalemia)

### 2. Shortened PR Interval (< 0.12 seconds)
A shortened PR interval typically signifies that the electrical impulse is bypassing the normal delay of the AV node, reaching the ventricles prematurely via an accessory pathway, or originating closer to the AV junction.

**Key Conditions:**
*   **Wolff-Parkinson-White syndrome (WPW)**: An accessory pathway (Bundle of Kent) causes premature ventricular excitation, shortening the PR interval and often creating a slurred upstroke on the QRS known as a delta wave.
*   **Lown-Ganong-Levine syndrome (LGL)**: Another pre-excitation syndrome characterized by a short PR interval but a normal QRS complex.
*   **Nodal rhythm**: The impulse originates in the [[Conducting System of the Heart|AV junction]] rather than the SA node, shortening the transit time.
*   **Atrial premature beats**: Can sometimes present with a shortened PR interval depending on the ectopic focus location.

## Summary of PR Interval Variations

| Condition Type | PR Interval Duration | Associated Medical Conditions |
| :--- | :--- | :--- |
| **Normal** | 0.12 - 0.20 seconds | Healthy heart; varies slightly with heart rate changes |
| **Prolonged** | > 0.20 seconds | First-degree AV block, Wenckebach phenomenon, Hypokalemia, Rheumatic carditis, Digitalis effect, Coronary artery disease |
| **Shortened** | < 0.12 seconds | Wolff-Parkinson-White syndrome, Lown-Ganong-Levine syndrome, Nodal rhythm, Atrial premature beats |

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
