---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 147
---

# Mechanical Properties of Cardiac Muscle

The mechanical properties of cardiac muscle allow the [[heart]] to act as a highly efficient, continuous pump throughout an individual's lifetime. These properties define how the myocardium responds to electrical stimuli, handles varying volumes of blood, and maintains rhythmic, non-fatiguing contractions.

#### 1. Preload
*   **Definition**: Preload is the degree to which the myocardium is stretched before it contracts. 
*   **In vivo equivalent**: It corresponds to the end-diastolic volume (EDV), which is the volume of blood stretching the ventricles at the end of diastole.
*   **Significance**: An increase in preload stretches the cardiac muscle fibers, optimizing the overlap of actin filaments and myosin filaments, which leads to a stronger subsequent contraction (as dictated by the Frank-Starling law).

#### 2. Afterload
*   **Definition**: Afterload is the resistance against which blood is expelled from the ventricles. 
*   **In vivo equivalent**: It corresponds to the arterial pressure or the resistance in the systemic circulation and [[pulmonary circulation]] that the heart must overcome to open the semilunar valves and eject blood.
*   **Significance**: If afterload increases (e.g., in [[Systemic hypertension|hypertension]]), the ventricles must generate greater active tension to eject the same stroke volume.

| Feature | Preload | Afterload |
| :--- | :--- | :--- |
| **Definition** | Tension/stretch on the muscle before it contracts | Resistance the muscle must overcome to shorten |
| **Clinical Equivalent** | End-diastolic volume (EDV) | Systemic vascular resistance or Aortic pressure |
| **Primary Effect** | Determines initial muscle fiber length | Determines tension required to eject blood |

#### 3. Contractility (Inotropy)
*   **Definition**: Contractility defines the intrinsic cardiac performance or force generated at a given preload and afterload. It reflects the chemical and mechanical capability of the ventricular musculature independent of fiber length.
*   **Mechanism**: Regulated primarily by the intracellular concentration of calcium ions ($Ca^{2+}$) available to bind to troponin C. 
*   **Modulation**:
    *   **Positive Inotropic Effect**: Sympathetic nervous system stimulation, circulating [[catecholamines]] (e.g., [[epinephrine]], [[norepinephrine]]), and drugs like [[digitalis]] increase contractility.
    *   **Negative Inotropic Effect**: Parasympathetic nervous system (vagal) stimulation, [[acidosis]], [[hypoxia]], and pharmacologic depressants decrease contractility.

#### 4. Refractory Period
Unlike skeletal muscle, cardiac muscle has a uniquely prolonged [[action potential]] accompanied by an extended refractory period that prevents it from being repeatedly stimulated before it has a chance to relax.

*   **Refractory Period (ARP)**:
    *   Extends from the firing level (depolarization) to one-third of repolarization.
    *   **Duration**: Approximately 200 ms in ventricular muscle.
    *   **Significance**: Even the strongest electrical stimulus cannot produce a new action potential during this time.
*   **Refractory Period (RRP)**:
    *   Extends from the end of the ARP to the start of after-depolarization.
    *   **Duration**: Approximately 50 ms.
    *   **Significance**: A stronger-than-normal stimulus can produce a propagated action potential.

> [!warning] Diagram Alert
> Action potential graph showing Phase 0, 1, 2, 3, 4 with the Absolute Refractory Period spanning the plateau and initial repolarization, followed by the Relative Refractory Period

> **Clinical Significance**: The long refractory period ensures that cardiac muscle cannot undergo [[tetanization]] (sustained contraction). If the heart were tetanized, it would not be able to relax and fill with blood, resulting in lethal cessation of [[cardiac output]].

#### 5. All-or-None Law
*   **Principle**: A threshold or suprathreshold stimulus applied to the cardiac muscle causes the entire syncytium to contract maximally. A subthreshold stimulus elicits no contraction at all.
*   **Anatomic Basis**: The heart functions as a functional syncytium because individual cardiac muscle cells are electrically connected through [[gap junctions]] situated in the [[intercalated discs]]. 
*   **Propagation**: Because of these low-resistance bridges, an action potential generated in one cell spreads rapidly to all other cells in the atrial syncytium or ventricular syncytium.

#### 6. Staircase Effect (Treppe / Bowditch Phenomenon)
*   **Principle**: When a series of stimuli are applied to a resting cardiac muscle at intervals of 1 to 2 seconds, the force of contraction increases incrementally for the first few stimuli before reaching a constant, maximum plateau.
*   **Mechanism**: The beneficial step-wise increase in contraction strength is due to specific intracellular changes:
    1.  Accumulation of intracellular calcium ions released from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] during each successive contraction.
    2.  An increase in muscle temperature.
    3.  A decrease in muscle viscosity.
    4.  An increase in local catecholamine release.

> **Mnemonic for Staircase Effect (Treppe) Causes:**
> **CATS** jump up the stairs!
> **C** - **C**alcium accumulation
> **A** - **A**drenaline/catecholamine release
> **T** - **T**emperature increase
> **S** - **S**luggishness (Viscosity) decreases

#### 7. Length-Tension Relationship & Frank-Starling Law
*   **Principle**: The Frank-Starling law of the heart states that the force of contraction (or stroke volume) is directly proportional to the initial length of the muscle fiber (which corresponds to end-diastolic volume) within physiological limits.
*   **Mechanisms**:
    *   **Actin-Myosin Overlap**: Stretching the cardiac muscle fiber optimizes the physical overlap between [[actin]] and [[myosin]] filaments, allowing a greater number of cross-bridges to form, thus generating maximal active tension.
    *   **Calcium Affinity**: Stretching the myocardium also enhances the affinity of troponin C for calcium ions, facilitating a stronger contraction.

> [!warning] Diagram Alert
> A length-tension curve demonstrating how active tension increases as initial myocardial fiber length increases, up to an optimal length, after which tension decreases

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
