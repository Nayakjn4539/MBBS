---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 565
---

# Cardiac Electrophysiology

### Fundamental Properties of the Myocardium
The [[cardiac muscle]] is a highly specialized tissue that possesses unique physiological properties enabling its continuous, rhythmic function. 
*   **Automaticity**: The intrinsic ability of specialized pacemaker cells to spontaneously generate rhythmic [[Action Potential|action potentials]] in the absence of external stimuli.
*   **Excitability**: The capacity of the cardiac cells to undergo depolarization in response to an electrical stimulus.
*   **Contractility**: The ability of the myocardium to contract adequately to pump blood out of the heart.
*   **Conductivity**: The ability to transmit electrical impulses systematically throughout the heart.

### Types of Cardiac Cells
The heart consists of two main types of cells based on their electrophysiological characteristics:
1. **Contracting cells**: Ordinary working myocardial fibers (atrial and ventricular muscle) that participate in the mechanical pumping action of the heart. They do not generate spontaneous impulses under normal conditions.
2. **Conducting cells**: Specialized cells comprising the sinoatrial node (SA node), atrioventricular node (AV node), bundle of His, and Purkinje system.

### The Cardiac Action Potential
The electrical activity of the heart is driven by the flow of ions across [[Cell Membrane|cell membranes]] through specific ion channels. The action potential differs significantly between non-pacemaker (fast-channel) and pacemaker (slow-channel) tissues.

> [!warning] Diagram Alert
> phases of the cardiac action potential showing ion movements in fast channel and slow channel cells

#### Fast Channel Response (Non-Pacemaker Cells)
This response is characteristic of atrial muscle, ventricular muscle, and Purkinje fibers.
*   **Phase 0 (Rapid depolarization)**: Triggered by a massive influx of Na+ ions through voltage-sensitive, fast-opening [[Ion channels and pores|sodium channels]] (mediated by NaV1.5 channels encoded by the *SCN5A gene*).
*   **Phase 1 (Early rapid repolarization)**: A brief phase caused by the closure of sodium channels and a transient outward movement of K+ ions (transient outward current, ITO).
*   **Phase 2 (Plateau phase)**: A sustained depolarization resulting from the inward movement of Ca2+ ions via L-type calcium channels (CaV1.2) balancing the outward K+ efflux. This calcium entry triggers calcium-induced calcium release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]], which is required for muscle contraction.
*   **Phase 3 (Final repolarization)**: Caused by the closure of [[Methods of Transport Across cell Membrane|calcium channels]] and the predominant outward flow of K+ ions via delayed rectifier potassium channels (IKr, IKs, IKur).
*   **Phase 4 ([[Resting membrane potential]])**: The membrane potential returns to a stable negative value (approximately -90 mV) and is maintained by the sodium-potassium ATPase.

#### Slow Channel Response (Pacemaker Cells)
This response is characteristic of the sinoatrial node and atrioventricular node.
*   **Phase 0 (Depolarization)**: Characterized by a slower depolarization driven primarily by the inward current of Ca2+ ions.
*   **Phase 3 (Repolarization)**: Driven by K+ efflux, returning the cell to its maximum diastolic potential.
*   **Phase 4 (Spontaneous diastolic depolarization)**: A slow, spontaneous depolarization during diastole caused by an inward positive current carried by sodium and calcium ions (the "funny current" or If mediated by HCN4 channels). This spontaneous rise to the threshold potential is what determines the heart rate.

### Comparison: Fast vs. Slow Channel Fibers

| Feature | Fast Channel Fibers | Slow Channel Fibers |
| :--- | :--- | :--- |
| **Location** | Atria, Ventricles, Purkinje fibers | Sinoatrial node, Atrioventricular node |
| **Predominant ion in Phase 0** | Na+ | Ca2+ |
| **Activation-inactivation kinetics** | Fast | Slow |
| **Resting membrane potential** | -60 to -70 mV (Activation threshold) | -45 to -55 mV (Activation threshold) |
| **Conduction velocity** | 0.5–5 m/sec (Highest in Purkinje fibers) | 0.01–0.1 m/sec (Lowest in AV node) |
| **Selective channel blocker** | Tetrodotoxin, Local anesthetics | Verapamil, Diltiazem |

> **Mnemonic to remember the order of Conduction Velocity (Fastest to Slowest):**
> **P**lease **A**lways **V**isit **AV**enue
> **P**urkinje > **A**tria > **V**entricles > **AV** node.

### Mechanisms of [[Cardiac Arrhythmias]]
Dysfunction in impulse generation or conduction at any site in the heart can cause an abnormality in cardiac rhythm.

**1. Disorders of Impulse Generation**
*   **Enhanced Automaticity**: Occurs when latent pacemakers or non-pacemaker cells (e.g., ischemic ventricular tissue) inappropriately develop rapid Phase 4 depolarization and fire faster than the normal sinoatrial node.
*   **Triggered Activity**: Results from afterdepolarizations (secondary oscillations in membrane voltage occurring before or after full repolarization).
    *   *Early afterdepolarizations (EADs)*: Occur during Phase 2 or 3 of the action potential and are often associated with prolonged QT intervals (e.g., causing Torsades de pointes).
    *   *Delayed afterdepolarizations (DADs)*: Occur during Phase 4 and are often driven by intracellular calcium overload, such as in the setting of digitalis toxicity.

**2. Disorders of Impulse Conduction**
*   **Heart Block**: Conduction failure where the electrical impulse is delayed or blocked completely, frequently at the AV node or bundle branches.
*   **Reentry**: The most common mechanism responsible for sustained tachyarrhythmias (e.g., [[Atrial fibrillation]], Ventricular tachycardia).

> [!warning] Diagram Alert
> schematic representation of unidirectional block and reentry mechanism in cardiac arrhythmias

**Conditions required for a Reentry Circuit:**
1.  A bifurcating anatomical or functional conduction pathway.
2.  **Unidirectional block** in one pathway branch (an impulse is blocked in the forward direction but can travel in a retrograde direction).
3.  Slowed conduction in the alternative pathway, allowing the previously blocked tissue time to recover and be re-excited, forming a continuous circular loop.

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
