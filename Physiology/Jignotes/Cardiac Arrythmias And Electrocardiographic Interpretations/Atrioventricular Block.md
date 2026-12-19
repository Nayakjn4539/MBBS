---
status: pending
tags: []
subject: Physiology
topic: Cardiac Arrythmias And Electrocardiographic Interpretations
up: 272
---

# Atrioventricular Block

### Atrioventricular (AV) Block

Atrioventricular block (AV block) is a cardiac rhythm disturbance characterized by a delay or complete interruption of impulse conduction from the atria to the ventricles. This conduction defect typically occurs at the level of the atrioventricular node or the bundle of His and is diagnosed primarily using an electrocardiogram (ECG).

> [!warning] Diagram Alert
> schematic representation of the cardiac conduction system showing the SA node, AV node, bundle of His, and Purkinje fibers

---

#### First-Degree Heart Block

In a **first-degree heart block**, all atrial impulses reach the ventricles, but the conduction is abnormally delayed, most commonly within the atrioventricular node. It is technically a conduction delay rather than a true "block."

*   **ECG Findings:** Characterized by an abnormally prolonged [[PR interval]] (> 0.20 seconds or 5 small squares on the ECG grid). The normal PR interval is 0.12 to 0.20 seconds.
*   **Pathophysiology:** Delay in conduction usually prolongs the PR interval up to 0.35 to 0.45 seconds. Above this threshold, conduction is often completely interrupted.
*   **Clinical Significance:** Usually benign and asymptomatic. Every [[P wave]] is followed by a QRS complex.

> [!warning] Diagram Alert
> electrocardiogram tracing demonstrating first-degree AV block with a consistently prolonged PR interval

---

#### Second-Degree Heart Block

In **second-degree heart block**, some but not all atrial impulses are conducted to the ventricles. This manifests on the ECG as one or more dropped ventricular beats (a P wave not followed by a QRS complex). It is divided into two distinct subtypes:

**1. Mobitz Type I (Wenckebach Phenomenon)**
*   **ECG Findings:** There is a progressive prolongation of the PR interval in successive cardiac cycles until a QRS complex is dropped. Following the dropped beat, the PR interval resets to normal or shortened, and the cycle of progressive lengthening begins again.
*   **Pathophysiology:** Typically denotes an abnormality or delay in the atrioventricular node.
*   **Clinical Significance:** Usually a benign condition. It is frequently seen in the setting of acute inferior [[Myocardial Infarction)|myocardial infarction]], digitalis toxicity, and acute carditis. Specific treatment is rarely required.

**2. Mobitz Type II**
*   **ECG Findings:** There is a fixed, constant PR interval before the dropped beats. A ventricular beat is dropped without any preceding progressive PR lengthening. It often occurs in a set conduction ratio, such as 2:1 (two P waves for every one QRS complex) or 3:1.
*   **Pathophysiology:** Generally caused by an abnormality below the AV node, specifically in the bundle of His or Purkinje system (infranodal block).
*   **Clinical Significance:** A serious and unstable condition. It is strongly associated with acute anterior myocardial infarction and degenerative diseases of the conduction system. It carries a high risk of progressing to complete heart block and frequently requires the implantation of an artificial pacemaker.

> [!warning] Diagram Alert
> electrocardiogram tracings comparing Mobitz type I Wenckebach phenomenon with progressive PR lengthening versus Mobitz type II with fixed PR intervals and dropped QRS complexes

---

#### Third-Degree (Complete) Heart Block

In **third-degree heart block** (or complete heart block), the conduction of impulses from the atria to the ventricles is completely interrupted. 

*   **ECG Findings:** The P wave and QRS complex bear absolutely no relationship to one another (a condition called atrioventricular dissociation). Both the atria and ventricles beat at their own independent rates.
*   **Pathophysiology:** The block can occur at the AV node (AV nodal block) or below it (infranodal block). Because normal supraventricular impulses are blocked, a subordinate pacemaker takes over. 
    *   If the block is at the AV node, an idioventricular rhythm originates from the AV node/bundle at about 45 beats/min.
    *   If the block is infranodal, the pacemaker is situated more peripherally in the conduction system, and the ventricular rate drops extremely low (15 to 20 beats/min).
*   **Clinical Consequences:** The abnormally slow ventricular rate results in inefficient pumping, profoundly decreased [[cardiac output]], and cerebral ischemia.
*   **[[Stokes-Adams Syndrome]]:** A clinical manifestation of complete heart block characterized by periodic fainting spells and dizziness (syncope) secondary to poor cerebral perfusion during prolonged intervals of ventricular standstill.
*   **Treatment:** Immediate and long-term management almost invariably requires the insertion of an artificial pacemaker to provide a continued and reliable rhythmic electrical stimulus to the ventricles.

> [!warning] Diagram Alert
> electrocardiogram tracing showing complete heart block with regular P waves and regular but independent widened QRS complexes at a slower rate

---

#### Summary of ECG Criteria for AV Blocks

| Degree of Block | PR Interval | P Waves to QRS Complexes | Clinical Severity |
| :--- | :--- | :--- | :--- |
| **First-Degree** | Constant, prolonged (> 0.20 sec) | 1:1 (Every P has a QRS) | Usually benign |
| **Second-Degree (Mobitz I)** | Progressively lengthening | Some P waves not followed by QRS | Often benign |
| **Second-Degree (Mobitz II)** | Constant (normal or prolonged) | Fixed or variable block (e.g., 2:1, 3:1) | Serious; potential to progress |
| **Third-Degree (Complete)** | Variable; totally dissociated | P waves and QRS are independent | Life-threatening |

---

#### High-Yield Mnemonic for Heart Blocks

To easily recall the ECG manifestations of the AV blocks, remember this clinical rhyme:

*   *If the R is far from P, then you have a **First Degree**.*
*   *Longer, longer, longer, drop! Then you have a **Wenckebach**.*
*   *If some Ps don't get through, then you have a **Mobitz II**.*
*   *If Ps and Qs don't agree, then you have a **Third Degree**.*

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
