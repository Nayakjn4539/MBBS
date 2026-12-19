---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 268
---

# Wolff Parkinson White Syndrome

*Please note: The detailed pathophysiological and clinical information regarding Wolff-Parkinson-White syndrome provided below is not derived from the provided sources, which only list this condition as a viva voce examination question. You may want to independently verify this outside information.*

### Wolff-Parkinson-White Syndrome (WPW)

**Definition & Pathophysiology**
Wolff-Parkinson-White syndrome is the most common pre-excitation syndrome of the [[heart]].
* Normally, electrical impulses from the sinoatrial node are delayed at the atrioventricular node to ensure proper ventricular filling before ventricular contraction occurs.
* In WPW, an abnormal extra electrical connection called the Bundle of Kent bypasses the atrioventricular node.
* This accessory pathway conducts impulses faster than the atrioventricular node, causing the ventricles to depolarize prematurely (a phenomenon known as pre-excitation).

**Electrocardiogram (ECG) Features**
The hallmark of Wolff-Parkinson-White syndrome on an electrocardiogram consists of three classic features:

| ECG Feature | Pathophysiological Basis |
| :--- | :--- |
| **Short [[PR interval]]** (< 0.12 seconds) | The electrical impulse bypasses the physiological delay of the atrioventricular node and travels rapidly down the accessory pathway. |
| **Delta wave** | Early, sluggish ventricular depolarization that spreads cell-to-cell through the ventricular myocardium rather than through the fast His-Purkinje system. This creates a slurred upstroke on the QRS complex. |
| **Wide QRS complex** (> 0.12 seconds) | Represents a fusion beat: the initial slow depolarization via the Bundle of Kent (delta wave) followed immediately by normal depolarization via the His-Purkinje system. |

*Note:* Patients may also exhibit secondary [[ST segment]] and [[T wave]] changes that are directed oppositely (discordant) to the major QRS complex deflection.

> [!warning] Diagram Alert
> ECG tracing showing a short PR interval, a slurred delta wave upstroke, and a widened QRS complex typical of WPW syndrome

**Mnemonic for WPW ECG Findings:**
Remember the letters **W-P-W**:
* **W**ide QRS complex
* **P**R short
* **W**ave is Delta

**Clinical Presentation & Arrhythmias**
While many individuals with a WPW pattern on their electrocardiogram remain asymptomatic, the presence of symptomatic [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] diagnoses the actual WPW syndrome. Patients are highly susceptible to tachyarrhythmias due to the formation of a re-entry circuit.

1. **Atrioventricular Reentrant Tachycardia (AVRT):**
   * **Orthodromic AVRT:** The impulse travels down the normal atrioventricular node and returns retrogradely up the accessory pathway. This produces a narrow QRS complex.
   * **Antidromic AVRT:** The impulse travels down the accessory pathway and returns retrogradely up the atrioventricular node. This produces a wide QRS complex that can mimic ventricular tachycardia.

2. **[[Atrial Fibrillation]] (AF) with WPW:**
   * A highly dangerous condition. The extremely rapid atrial impulses of atrial fibrillation bypass the rate-limiting atrioventricular node and conduct rapidly down the Bundle of Kent.
   * This can lead to exceedingly high ventricular rates and may degenerate into fatal ventricular fibrillation.

**Management Principles**
* **Acute Management (Stable Orthodromic AVRT):** Vagal maneuvers or intravenous adenosine are used to transiently block the atrioventricular node and break the re-entry circuit.
* **Acute Management (AF with WPW):** Atrioventricular node blocking agents (such as beta-blockers, [[calcium channel blockers]], and [[digoxin]]) are **strictly contraindicated**. They block the normal pathway and force all rapid impulses down the accessory pathway, worsening the [[tachycardia]]. Treatment involves intravenous procainamide, amiodarone, or immediate synchronized cardioversion.
* **Definitive Treatment:** Radiofrequency catheter ablation of the accessory pathway is the curative treatment of choice for symptomatic patients.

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
