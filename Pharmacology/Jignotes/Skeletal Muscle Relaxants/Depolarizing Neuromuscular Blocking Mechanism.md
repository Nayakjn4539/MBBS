---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 350
---

# Depolarizing Neuromuscular Blocking Mechanism

### Mechanism of Action: Depolarizing Neuromuscular Blockers

Succinylcholine (also known as suxamethonium) is the only clinically used depolarizing neuromuscular blocker. Another historically noted agent is decamethonium. 

*   **Binding and Activation:** Succinylcholine functions as an acetylcholine analogue. It binds directly to the [[nicotinic receptors]] (Nm receptors) situated on the motor end plate of the neuromuscular junction.
*   **Persistent Stimulation:** Unlike [[acetylcholine]], which is instantly degraded by synaptic acetylcholinesterase, succinylcholine resists immediate degradation. It acts as an agonist, causing persistent depolarization of the muscle membrane.
*   **Initial Response:** This persistent stimulation causes a brief period of uncontrolled muscle contractions, clinically observed as muscle fasciculations.

> [!warning] Diagram Alert
> mechanism of action of depolarizing neuromuscular blockers showing phase I and phase II blocks at the neuromuscular junction

### Phases of Depolarizing Blockade

The blockade progresses through two distinct, time-dependent phases:

#### 1. Phase I Block (Depolarizing Phase)
*   **Physiological State:** The motor end plate remains in a state of constant depolarization. 
*   **Result:** Because the membrane cannot repolarize, it becomes refractory to subsequent nerve impulses, culminating in a flaccid paralysis.
*   **Reversibility:** Administering anticholinesterases (like neostigmine) **cannot** reverse a Phase I block; doing so actually *enhances* and prolongs the blockade.

#### 2. Phase II Block (Desensitizing Phase)
*   **Physiological State:** With continuous infusion or high doses of succinylcholine, the membrane gradually repolarizes. However, the nicotinic receptors become desensitized and remain unresponsive to acetylcholine.
*   **Result:** The physiological presentation shifts to resemble a competitive nondepolarizing block.
*   **Reversibility:** Unlike Phase I, a Phase II block can be partially reversed by the administration of anticholinesterases (e.g., neostigmine).

### Table: Comparison of Phase I and Phase II Block

| Feature | Phase I Block | Phase II Block |
| :--- | :--- | :--- |
| **Membrane Potential** | Depolarized | Repolarized |
| **Muscle Response** | Initial muscle fasciculations followed by flaccid paralysis | Flaccid paralysis (resembles a competitive block) |
| **Reversal by neostigmine**| No (Blockade is enhanced) | Yes (Partially reversed) |
| **Onset** | Immediate after injection | After prolonged use or high dosage |

### Pharmacokinetics and Metabolism

*   **Onset and Duration:** Characterized by a very rapid onset (1 to 1.5 minutes) and an ultra-short duration of action (5 to 8 minutes).
*   **Enzymatic Degradation:** It is not metabolized by the synaptic enzyme acetylcholinesterase. Instead, its action is terminated as it diffuses away from the neuromuscular junction and is rapidly hydrolyzed in the plasma by plasma cholinesterase (also known as pseudocholinesterase or butyrylcholinesterase).
*   **Atypical Metabolism:** In patients with [[Chronic Liver Disease|liver disease]] or a genetic deficiency of plasma cholinesterase (atypical pseudocholinesterase), the drug is not broken down normally. This leads to life-threatening prolonged apnea and necessitates prolonged mechanical ventilation.

### Clinical Indications

Due to its rapid onset and short duration, succinylcholine is the preferred agent for brief procedures requiring rapid muscle relaxation:
*   Facilitating rapid sequence [[endotracheal intubation]].
*   Brief diagnostic interventions (e.g., endoscopies).
*   Orthopedic manipulations.
*   Preventing severe trauma and fractures during electroconvulsive therapy.

### Adverse Effects and Complications

*   **Myalgia:** Postoperative muscle soreness caused by the physical trauma of the initial muscle fasciculations.
*   **[[Hyperkalemia]]:** Massive efflux of potassium (K+) from intracellular sites into the plasma. This can trigger life-threatening [[cardiac arrhythmias]] or [[cardiac arrest]]. *Contraindicated in patients with massive soft tissue injury, major burns, or paraplegia.*
*   **[[Malignant Hyperthermia]]:** A potentially fatal hypermetabolic state characterized by muscle rigidity, severe [[hyperthermia]], and [[metabolic acidosis]]. Typically triggered when succinylcholine is used alongside halogenated inhalational anesthetics (e.g., [[halothane]] or [[isoflurane]]). Treated aggressively with intravenous dantrolene.
*   **Histamine Release:** Direct action on mast cells can lead to bronchospasm and [[Postural Hypotension|hypotension]] (though generally less severe than with competitive blockers like tubocurarine).
*   **Cardiovascular Effects:** Can trigger [[bradycardia]] through the direct stimulation of cardiac [[muscarinic receptors]]. 

### Mnemonic
To easily remember the major adverse effects of Succinylcholine, think of the word **M A S H**:
*   **M** - **M**alignant hyperthermia
*   **A** - **A**pnea (prolonged in pseudocholinesterase deficiency)
*   **S** - **S**ore muscles (myalgia from fasciculations)
*   **H** - **H**yperkalemia (and **H**istamine release)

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
