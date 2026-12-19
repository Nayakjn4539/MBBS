---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 265
---

# Electrocardiographic Changes in Acute Myocardial Infarction

The hallmark of an acute myocardial infarction (AMI) is the elevation of the [[ST segment]] in the electrocardiographic leads overlying the affected area of the myocardium. These specific electrical alterations occur due to the underlying cellular death, ischemia, and altered membrane polarization within the myocardial tissue.

#### Localization of Myocardial Infarction
By identifying the specific leads demonstrating ST segment elevation, the anatomical location of the [[Myocardial Infarction)|myocardial infarction]] can be accurately mapped. Reciprocal leads on the opposite side of the [[heart]] will typically demonstrate ST segment depression.

| Infarct Location | Leads Showing ST Elevation |
| :--- | :--- |
| **Anterior MI** | Lead I, aVL, V3-V5 |
| **Lateral MI** | Lead I, aVL, V6 |
| **Inferior (Posterior) MI** | Lead II, Lead III, aVF |
| **Septal MI** | V1-V3 |

> **Mnemonic for Lead Localization: "SALI"**
> *   **S**eptal: V1-V2 (often extending to V3)
> *   **A**nterior: V3-V4 (plus Lead I, aVL, V5 for broad anterior)
> *   **L**ateral: V5-V6, Lead I, aVL
> *   **I**nferior: Leads II, III, aVF

#### Serial Electrocardiographic Patterns
The electrocardiogram (ECG) undergoes a predictable, time-dependent evolution following the complete occlusion of a coronary artery.

> [!warning] Diagram Alert
> flowchart showing the normal ecg wave evolving into hyperacute st elevation, followed by q wave formation, t wave inversion, and eventually a normalized t wave with a persistent pathological q wave

*   **Very Early Pattern (Hours after infarction):** The earliest manifestation is profound ST segment elevation in the leads overlying the infarct. Simultaneously, reciprocal ST segment depression appears in the opposing leads. 
*   **Later Pattern (Hours to days):** Abnormal Q waves or QS complexes begin to appear in the affected leads, indicating full-thickness necrosis. The ST segment elevation persists but decreases in amplitude, and T waves begin to invert.
*   **Late Established Pattern (Days to weeks):** The ST segment subsides and becomes isoelectric. The T waves become symmetrically and deeply inverted in the leads that previously showed elevation, and tall in leads that had depression. The Q waves and QS complexes persist. 
*   **Very Late Pattern (Months to years):** The deeply inverted T waves gradually return to normal over time. However, the abnormal Q waves and QS complexes typically persist for the remainder of the patient's life as an electrical "scar".

#### Definition of Pathological Q Waves
While small, physiological Q waves can be normal (due to septal depolarization), a pathological Q wave serves as a critical marker of myocardial necrosis. A [[Q wave]] is considered pathological if it meets the following criteria:
1.  The depth of the Q wave is greater than 25% of the height of the ensuing [[R wave]].
2.  The duration of the Q wave is greater than 0.04 seconds.

#### Physiological Basis of ST Segment Elevation (Current of Injury)
The classic ST segment elevation seen in AMI is driven by three major mechanisms of abnormal membrane polarization that create a [[current of injury]]. Because the damaged myocardial cells leak intracellular ions and lose their energy-dependent pumps, electrical gradients form between normal and infarcted tissue. 

| Defect in Infarcted Cells | Direction of Current Flow | Resultant ECG Change in Overlying Leads |
| :--- | :--- | :--- |
| **Rapid repolarization** | Out of the infarct | ST segment elevation |
| **Decreased resting membrane potential** | Into the infarct | TQ segment depression (recorded by the ECG machine as ST segment elevation) |
| **Delayed depolarization** | Out of the infarct | ST segment elevation |

*Mechanism detail:* During rapid repolarization, the infarcted tissue repolarizes faster than surrounding normal tissue due to the fast opening of potassium channels, making the normal region negative relative to the infarct. Since current flows from positive to negative, the net flow goes *out* of the infarct toward the overlying ECG electrode, generating a positive deflection between the [[S wave]] and [[T wave]]. Furthermore, a loss of the [[resting membrane potential]] causes a continuous current flow *into* the infarct during ventricular diastole, physically causing TQ segment depression; however, modern ECG electronics offset this baseline shift, making it artificially manifest as ST segment elevation.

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
