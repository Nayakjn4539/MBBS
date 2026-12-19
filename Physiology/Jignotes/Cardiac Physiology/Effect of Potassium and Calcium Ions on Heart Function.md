---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 179
---

# Effect of Potassium and Calcium Ions on Heart Function

The ionic composition of the [[extracellular fluid]] has profound effects on the [[electrophysiology]] and mechanical pumping ability of the myocardium. The precise homeostatic control of Potassium (K+) and Calcium (Ca2+) is critical because even minor deviations can lead to fatal [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] and [[cardiac arrest]].

#### 1. Effect of Potassium (K+) Ions
Potassium is the primary intracellular cation, and its extracellular concentration is tightly regulated (normally around 3.5 to 5.0 mEq/L). The [[resting membrane potential]] of cardiac myocytes is highly permeable and sensitive to extracellular K+ levels. 

**A. [[Hyperkalemia]] (Excess Extracellular Potassium)**
An elevation in extracellular K+ (e.g., 8 to 12 mEq/L) drastically alters cardiac function, leading to a severely weakened, dilated, and flaccid heart.
*   **Mechanism on Resting Membrane Potential:** High extracellular K+ reduces the concentration gradient across the [[sarcolemma]], shifting the resting membrane potential to a less negative (more depolarized) value (e.g., from -90 mV to -70 mV or -60 mV). 
*   **Effect on [[Action Potential]]:** This partial depolarization initially makes it easier to fire an action potential. However, sustained depolarization keeps the voltage-gated sodium channels (fast sodium channels) in an inactivated, closed state. 
*   **Consequences:** 
    *   Decreased rate of rise of the action potential (Phase 0).
    *   Markedly slowed conduction velocity of the cardiac impulse.
    *   Blockade of conduction through the atrioventricular bundle (A-V bundle).
    *   Extreme weakness of the heart, [[bradycardia]], ventricular fibrillation, and ultimately asystole (cardiac arrest).

**B. [[Hypokalemia]] (Decreased Extracellular Potassium)**
*   **Mechanism:** A decrease in extracellular K+ increases the concentration gradient, which hyperpolarizes the resting membrane potential (makes it more negative).
*   **Consequences:** This hyperpolarization makes it more difficult for the cardiac myocytes to reach threshold, requiring a larger depolarizing current to initiate an action potential. Severe hypokalemia severely disrupts repolarization and can lead to dangerous [[cardiac arrhythmias]].

> [!warning] Diagram Alert
> schematic showing the shift in the cardiac resting membrane potential and action potential upstroke during normokalemia, hyperkalemia, and hypokalemia

#### 2. Effect of Calcium (Ca2+) Ions
Calcium ions are fundamentally responsible for [[excitation-contraction coupling]] in [[cardiac muscle]]. During the plateau phase of the cardiac action potential, extracellular Ca2+ enters the cell through L-type calcium channels, triggering further Ca2+ release from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (calcium-induced calcium release).

**A. [[Hypercalcemia]] (Excess Extracellular Calcium)**
*   **Mechanical Effects:** Because Ca2+ directly initiates the contractile process by binding to troponin C, elevated extracellular Ca2+ initially increases myocardial contractility (a positive inotropic effect). 
*   **Extreme Cases:** An extreme excess of Ca2+ causes the heart to go into calcium rigor (a state of continuous, spastic contraction). 

**B. [[Hypocalcemia]] (Decreased Extracellular Calcium)**
*   **Mechanical Effects:** A deficit of Ca2+ depresses excitation-contraction coupling, causing cardiac flaccidity, similar to the effects of hyperkalemia. The heart's force of contraction is noticeably decreased.

---

### Electrocardiogram (ECG) Changes in Electrolyte Imbalances

Changes in Potassium and Calcium manifest distinctly on the electrocardiogram (ECG).

| Electrolyte Imbalance | Primary Cardiac Effects | Characteristic ECG Changes |
| :--- | :--- | :--- |
| **Hyperkalemia** | Flaccid, weak heart; sluggish conduction; bradycardia | Tall, peaked (tented) T waves; prolonged [[PR interval]]; depressed [[ST segment]]; widened QRS complex; eventual loss of [[P wave]]; sine wave pattern. |
| **Hypokalemia** | Hyperpolarized membrane; increased risk of arrhythmias | Prolonged PR interval; prominent [[U wave]]; ST segment depression; flattened or inverted T waves. |
| **Hypercalcemia** | Increased contractility; calcium rigor | Shortened [[QT interval]]; flattened T waves. |
| **Hypocalcemia** | Decreased contractility; cardiac flaccidity | Prolonged ST segment; lengthened QT interval. |

> **💡 Memory Mnemonics:**
> *   **Hyperkalemia ECG:** Think **"Tall Tents"** (Hyperkalemia makes the T waves stand up tall and peaked like a tent).
> *   **Calcium and the QT interval:** They have an **INVERSE** relationship. 
>     *   **High** Calcium = **Short** QT
>     *   **Low** Calcium = **Long** QT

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
