---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antiarrythmic Drugs
up: 588
---

# Pathophysiology of Cardiac Arrythmias

### Overview of Cardiac Electrophysiology

Unlike skeletal muscle, the heart contains specialized myocardial cells that exhibit automaticity, meaning they intrinsically generate rhythmic [[Action Potential|action potentials]] in the absence of external stimuli. This spontaneous depolarization is fastest in the sinoatrial (SA) node, which serves as the primary pacemaker for the entire heart. The cardiac action potential is divided into distinct phases governed by the sequential opening and closing of specific ion channels.

*   **Phase 0 (Rapid Depolarization):** Driven by an inward positive current carried by voltage-sensitive [[Ion channels and pores|sodium channels]].
*   **Phase 1 (Early Repolarization):** Brief initial repolarization phase.
*   **Phase 2 (Plateau Phase):** Characterized by increased conductance and inward flow of calcium via L-type calcium channels, which triggers calcium-induced calcium release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] for [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].
*   **Phase 3 (Repolarization):** Driven by an outward current through delayed rectifying potassium channels, restoring the negative membrane potential. 
*   **Phase 4 (Pacemaker Potential):** A slow, spontaneous diastolic depolarization unique to pacemaker cells. It results from a combination of increasing inward currents (such as the If or "funny" current via HCN channels and T-type calcium channels) and declining outward potassium currents.

> [!warning] Diagram Alert
> normal cardiac action potential phases mapping the specific ion channel fluxes responsible for depolarization and repolarization

### Fundamental Mechanisms of Arrhythmogenesis

Dysfunction in the generation or conduction of electrical impulses at any site in the heart can disrupt the normal rhythm, resulting in [[cardiac arrhythmias]]. The pathophysiology of these disturbances is broadly categorized into two main groups: abnormal impulse generation and abnormal impulse conduction.

#### 1. Abnormal Impulse Generation
This occurs when the physiological pacemaker is bypassed or disrupted by aberrant electrical activity.

*   **Enhanced Automaticity:** Ectopic pacemaker cells or ordinary myocardial cells begin to discharge at an abnormally high frequency. This abnormal firing overtakes the SA node and assumes control of the cardiac rhythm.
*   **Triggered Activity:** This involves abnormal, secondary depolarizations known as afterdepolarizations, which are strictly dependent on a preceding normal action potential.
    *   *Early Afterdepolarizations (EADs):* Occur before repolarization is complete (during Phase 2 or Phase 3). They are strongly associated with a prolonged [[QT interval]] and are the primary mechanism underlying Torsades de pointes. EADs are frequently provoked by potassium channel blockers or electrolyte disturbances like [[hypokalemia]].
    *   *Delayed Afterdepolarizations (DADs):* Occur after full repolarization (during Phase 4). They are classically driven by intracellular calcium overload, which triggers an inward transient current. DADs are the hallmark mechanism of digoxin toxicity and can also be induced by excessive catecholamine stimulation.

#### 2. Abnormal Impulse Conduction
These arrhythmias arise from structural or functional abnormalities in the pathways through which electrical signals travel.

*   **Reentry (Reentrant Circuits):** This is the most common electrophysiological mechanism underlying clinically significant arrhythmias. An electrical impulse fails to die out and instead recirculates within the heart, causing an extra or irregular heartbeat. For a reentrant circuit to form, three strict conditions must be present:
    1.  An anatomical or functional bifurcated conduction pathway (e.g., an accessory pathway or ischemic scar tissue).
    2.  A unidirectional block in one of the pathways, preventing the forward propagation of the impulse.
    3.  Slowed conduction in the alternative, unblocked pathway, which allows the previously blocked tissue enough time to recover its excitability and be re-excited in a retrograde direction.
*   **Conduction Block:** Fibrosis or ischemic damage to the conducting system (frequently the atrioventricular (AV) node) prevents impulse propagation. This manifests as bradyarrhythmias or complete heart block, forcing the atria and ventricles to beat independently of one another.

> [!warning] Diagram Alert
> a schematic representation of a unidirectional block creating a reentrant conduction pathway

### Common Precipitating Factors (Etiologies)

Arrhythmias rarely occur in a vacuum; they are typically triggered by underlying physiological stressors or structural damage. 

*   **[[Hypoxia]] and Myocardial Ischemia:** Reductions in oxygen supply rapidly alter cell membrane stability and ion channel recovery.
*   **Electrolyte Disturbances:** Hypokalemia is a critical risk factor, as it diminishes repolarization reserves, impairs the [[sodium-potassium pump]], and drastically increases the risk of both afterdepolarizations and ventricular fibrillation.
*   **Sympathetic Overactivity:** Heightened sympathetic tone increases intracellular calcium and spontaneous depolarization rates.
*   **Proarrhythmic Drugs:** Many medications, including cardiac glycosides and ironically, antiarrhythmic drugs themselves, can precipitate life-threatening arrhythmias.

### Clinical Correlates of Arrhythmia Mechanisms

| Arrhythmia Type | Primary Pathophysiological Mechanism |
| :--- | :--- |
| **[[Atrial fibrillation]] / [[Atrial flutter]]** | Anatomically defined micro- or macro-reentry in the atria. |
| **Paroxysmal Supraventricular Tachycardia (PSVT)** | Reentry specifically involving the region of the AV node. |
| **Wolff-Parkinson-White syndrome** | Reentry utilizing an anatomical accessory pathway connecting the atria and ventricles. |
| **Ventricular Tachycardia (VT)** | Often due to reentry circulating around scarred myocardial tissue following a [[Myocardial Infarction)\|myocardial infarction]]. |
| **Torsades de pointes** | Triggered activity resulting from Early Afterdepolarizations (EADs) due to prolonged repolarization. |
| **Ventricular Fibrillation (VF)** | Completely disorganized, chaotic reentry leading to a loss of cardiac output. |

> **Mnemonics for Arrhythmia Mechanisms!**
> Remember the core arrhythmogenic mechanisms with the acronym **A.R.T.**:
> *   **A**utomaticity (Enhanced)
> *   **R**eentry (Most common)
> *   **T**riggered Activity (Afterdepolarizations)
>
> Struggling to tell Afterdepolarizations apart?
> *   **EAD**s = **E**arly (Phase 2/3) And **E**longated QT. 
> *   **DAD**s = **D**igoxin And **D**epolarized later (Phase 4).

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
