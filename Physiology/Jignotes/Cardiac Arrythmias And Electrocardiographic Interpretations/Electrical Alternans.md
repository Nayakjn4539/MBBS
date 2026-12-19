---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 275
---

# Electrical Alternans

*Information Notice: The specific electrocardiographic phenomenon of electrical alternans is drawn from external medical knowledge, as the provided sources primarily focus on the related mechanical phenomenon, pulsus alternans.*

### Electrical Alternans

#### Definition
Electrical alternans is a phenomenon observed on an electrocardiogram (ECG) characterized by a beat-to-beat alternation in the amplitude, electrical axis, or morphology of the QRS complex (and occasionally the [[P wave]] and [[T wave]]), despite a regular underlying rhythm. 

#### Pathophysiology
The exact mechanism of electrical alternans depends on the underlying pathology, but it is most famously associated with fluid around the heart:
*   **The Swinging Heart Syndrome:** In the presence of a massive [[pericardial effusion]], the heart is unmoored from its normal anatomical constraints and floats in the fluid-filled pericardial sac. With each contraction, the heart swings back and forth like a pendulum. This changes the anatomical axis of the heart relative to the fixed surface ECG electrodes, causing the QRS complex to appear taller on one beat and shorter on the next.
*   **Conduction Delays:** Rate-dependent conduction block or delayed recovery in the His-Purkinje system can cause alternating conduction pathways, often seen during rapid tachyarrhythmias (e.g., supraventricular tachycardia).
*   **Intracellular Calcium Handling:** Alternans in intracellular calcium release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] can cause T-wave alternans, which indicates repolarization instability and carries a high risk for ventricular fibrillation and sudden cardiac death.

> [!warning] Diagram Alert
> Illustration showing a heart suspended in a large pericardial effusion, demonstrating the pendulum-like swinging motion that alters the electrical axis between consecutive beats.

#### Electrocardiographic Features
| Feature | Description |
| :--- | :--- |
| **QRS Alternans** | The height (amplitude) of the R wave or depth of the S wave strictly alternates between consecutive beats. |
| **Total Electrical Alternans** | Beat-to-beat alternation involving the P wave, QRS complex, and T wave. This is highly specific for cardiac tamponade. |
| **T-wave Alternans** | Beat-to-beat alternation in the amplitude or shape of the T wave. Visually subtle but strongly associated with arrhythmogenesis and long QT syndrome. |

#### Clinical Significance & Associated Conditions
*   **Cardiac Tamponade:** The discovery of electrical alternans is a major red flag for cardiac tamponade. This is a life-threatening emergency where fluid compresses the heart chambers, severely restricting ventricular filling and decreasing stroke volume and [[cardiac output]].
*   **Large Pericardial Effusions:** Typically malignant, uremic, or inflammatory in origin.
*   **Atrioventricular Reentrant Tachycardia (AVRT):** QRS alternans is a common finding during orthodromic AVRT. 

#### Comparison: Electrical Alternans vs. Pulsus Alternans
It is crucial to differentiate this electrical ECG finding from its mechanical counterpart:
*   **Electrical Alternans:** An alternating *electrical amplitude* seen on the ECG monitor.
*   **Pulsus Alternans:** An alternating *mechanical pulse pressure* (a strong peripheral pulse followed by a weak pulse). This is a classic physical exam finding observed in severe [[heart failure]]. It is physiologically driven by alternating stroke volumes ejected by a severely compromised left ventricle.

#### Mnemonic for Electrical Alternans
To remember the primary clinical association, think of the word **SWING**:
*   **S**winging heart in fluid
*   **W**aves (QRS) alternate in amplitude
*   **I**ndicates pericardial effusion or cardiac tamponade
*   **N**eed urgent echocardiogram
*   **G**rossly reduced cardiac output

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
