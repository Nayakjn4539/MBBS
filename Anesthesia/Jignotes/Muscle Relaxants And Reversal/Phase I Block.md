---
status: pending
tags: []
subject: Anesthesia
topic: Muscle Relaxants And Reversal
up: 123
---

# Phase I Block

# Phase I Block (Depolarizing Neuromuscular Blockade)

Phase I block is a specific type of neuromuscular blockade produced exclusively by depolarizing muscle relaxants, with **succinylcholine (SCh)** being the only drug in this class used in clinical practice. It is characterized by an initial sustained depolarization of the muscle end-plate that prevents subsequent neural impulse transmission.

### Pathophysiology and Mechanism of Action

To understand Phase I block, you must understand the normal physiology of the neuromuscular junction (NMJ) and how succinylcholine subverts it:
*   **Structural Mimicry:** Succinylcholine essentially consists of two joined acetylcholine (ACh) molecules. Like ACh, it binds to the alpha-subunits of the postjunctional nicotinic cholinergic receptors.
*   **Sustained Depolarization:** Unlike ACh, which is hydrolyzed in milliseconds by true acetylcholinesterase at the NMJ, succinylcholine is *not* metabolized locally at the synaptic cleft. It remains bound to the receptors, keeping the ion channels open and causing a prolonged depolarization of the motor end-plate.
*   **Sodium Channel Inactivation:** Muscle contraction relies on voltage-gated sodium channels opening to propagate an action potential. However, these sodium channels are time-limited. Following the initial excitation, the continuous depolarization traps these perijunctional sodium channels in an *inactivated* state. 
*   **Resultant Paralysis:** The sodium channels cannot reopen and reset until the motor end-plate repolarizes. Because succinylcholine prevents repolarization, the muscle remains flaccid and paralyzed. This is the defining mechanism of a Phase I block.

### Clinical Presentation

*   **Fasciculations:** Because succinylcholine initially acts as an agonist and fires the receptors, the onset of a Phase I block is visually preceded by disorganized, transient skeletal muscle contractions called fasciculations. 
*   **Myalgia:** These uncoordinated, vigorous contractions often lead to postoperative muscle pain (myalgia), particularly in the neck, back, and abdomen, most commonly seen in young, ambulatory adults.

### Neuromuscular Monitoring Characteristics 

Identifying a Phase I block using a peripheral nerve stimulator (usually evaluating the adductor pollicis muscle) is a high-yield exam topic. The hallmark of a Phase I block is a **constant but diminished** response without any fade.

*   **Single Twitch:** Decreased in amplitude (dose-dependent).
*   **Train-of-Four (TOF):** All four twitches decrease simultaneously and equally in amplitude. **There is NO fade**. The TOF ratio (T4/T1) remains > 0.7 or near 1.0 until the twitches disappear entirely.
*   **Tetanic Stimulation (50-100 Hz):** Produces a sustained contraction with a diminished amplitude. **There is NO fade**. 
*   **Post-Tetanic Facilitation/Count (PTF/PTC):** **Absent.** Tetanic stimulation does not recruit extra receptors to overcome the block, because the membrane is already refractory due to continuous depolarization.

### Metabolism and Reversal (The "No Antidote" Rule)

A critical concept for Phase I block is that **it cannot be reversed with standard pharmacologic antagonists**. In fact, giving a reversal agent is dangerous in this setting.

*   **Termination of Action:** SCh action is terminated purely by its diffusion away from the NMJ into the extracellular fluid and plasma. Once in the plasma, it is rapidly hydrolyzed by **pseudocholinesterase** (also known as plasma cholinesterase or butyrylcholinesterase), an enzyme synthesized by the liver. 
*   **Why Anticholinesterases Worsen Phase I Block:** Administering an acetylcholinesterase inhibitor (like neostigmine or edrophonium) will *augment and prolong* a Phase I block. This happens via two mechanisms:
    1.  By inhibiting acetylcholinesterase, they increase the concentration of ACh at the NMJ, which adds to the sustained depolarization.
    2.  Neostigmine also inhibits plasma pseudocholinesterase, delaying the systemic metabolism and clearance of succinylcholine.

### Transition to Phase II Block (Dual Block)

If a patient is exposed to prolonged or excessive doses of succinylcholine (typically > 3-5 mg/kg total dose), the membrane begins to repolarize, but the receptors remain desensitized to acetylcholine. The block characteristics change and begin to mimic a nondepolarizing blockade. 
*   **Diagnosis of Phase II:** The appearance of **fade** on Train-of-Four monitoring after succinylcholine administration is pathognomonic for a Phase II block. 

### Comparison Table: Phase I vs. Phase II Block

| Feature | Phase I Block (Depolarizing) | Phase II Block (Desensitization) |
| --- | --- | --- |
| **Causative Agent** | Succinylcholine (standard intubating dose) | Succinylcholine (high dose or prolonged infusion) |
| **Response to Single Twitch** | Decreased | Decreased |
| **Train-of-Four (TOF)** | Constant but diminished <br> **(NO FADE)** | Progressively diminishes <br> **(FADE PRESENT)** |
| **TOF Ratio** | > 0.7 | < 0.3 |
| **Tetanic Stimulation** | Sustained but diminished | Fade present |
| **Post-Tetanic Facilitation** | Absent | Present |
| **Effect of Anticholinesterases (Neostigmine)** | **Augments** (Prolongs block) | **Antagonizes** (May reverse block, but unpredictable) |
| **Effect of Nondepolarizing Agents** | Antagonizes (Protects against fasciculations) | Augments (Worsens block) |

*[Table compiled from sources: 637, 755]*

### Memory Aid: The "ONE" in Phase ONE Block

To easily recall the unique features of a Phase I Block, remember **Phase ONE**:
*   **O** - **O**n-and-On Depolarization (sustained opening of receptors traps Na+ channels in an inactivated state).
*   **N** - **N**o Fade (Train-of-four and tetanus responses are diminished equally, without fading).
*   **E** - **E**nzyme Prolongs it (Anticholinerst**E**rases like neostigmine will worsen the block, not fix it).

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
