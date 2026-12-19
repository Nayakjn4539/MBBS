---
status: pending
tags: []
subject: Physiology
topic: Neuromuscular Transmission
up: 110
---

# Drugs and Toxins Affecting Neuromuscular Transmission

The Neuromuscular Junction (NMJ) is highly susceptible to various pharmacological agents and biological toxins. These substances can either block or stimulate neuromuscular transmission by interacting with specific presynaptic or postsynaptic mechanisms.

> [!warning] Diagram Alert
> Schematic representation of the neuromuscular junction showing the presynaptic terminal, synaptic cleft, and postsynaptic motor end plate, with specific markers indicating the sites of action for Botulinum toxin, Hemicholinium, Curare, Succinylcholine, and Neostigmine

#### I. Blockers of Neuromuscular Transmission
These agents prevent the transmission of impulses from the motor neuron to the skeletal muscle fiber, resulting in muscle weakness or paralysis. They are broadly classified by their site of action.

##### A. Presynaptic Blockers
These drugs and toxins interfere with the synthesis, storage, or release of [[Acetylcholine]] (ACh).

1.  **Inhibitors of ACh Synthesis and Uptake**
    *   **Hemicholinium**: Competitively inhibits the choline transporter (CHT) on the presynaptic terminal. This blocks choline uptake, causing depletion of ACh stores and a subsequent decrease in the [[End Plate Potential]] (EPP).
    *   **Triethyl choline**: Interferes with Acetylcholine synthesis.
2.  **Inhibitors of ACh Storage**
    *   **Vesamicol**: Blocks the vesicle-associated transporter (VAT), preventing the packaging of newly synthesized ACh into synaptic vesicles.
3.  **Inhibitors of ACh Release**
    *   **[[Botulinum toxin]]**: A potent bacterial toxin from *Clostridium botulinum*. It cleaves specific SNARE proteins essential for vesicle fusion:
        *   Toxins A and E cleave **SNAP-25**.
        *   Toxin B cleaves **Synaptobrevin** (VAMP).
        *   Toxin C cleaves **Syntaxin**.
        *   *Clinical Consequence*: Prevents ACh exocytosis, leading to **flaccid paralysis**. (Therapeutically used as Botox for [[achalasia cardia]], [[strabismus]], blepharospasm, and wrinkles).
    *   **[[Streptomycin]]**: Certain aminoglycoside antibiotics can interfere with calcium influx, impairing ACh release.

##### B. Postsynaptic Blockers
These agents act on the motor end plate by interacting with the Nicotinic acetylcholine receptors (AChR).

1.  **Competitive (Nondepolarizing) Blockers**
    *   **Examples**: **Tubocurarine** (active ingredient in curare), **Gallamine**, and **Bungarotoxin** (from snake venom).
    *   **Mechanism**: These drugs bind to the AChR competitively but lack biological activity (they do not open the ion channels). They occupy the receptor sites, preventing ACh from binding. Because they are not degraded by **Acetylcholinesterase** (AChE), they effectively silence the motor end plate.
2.  **Depolarizing Blockers (Receptor Stimulators)**
    *   **Examples**: **Decamethonium**, **Suxamethonium** (also known as Succinylcholine).
    *   **Mechanism**: These agents bind to the AChR and cause a persistent, prolonged depolarization of the muscle membrane. Because the membrane cannot repolarize, it becomes refractory to further stimulation, leading to flaccid paralysis. 
    *   *Note*: Suxamethonium is eventually broken down (after about 5 minutes) by pseudocholinesterase in the plasma.

---

#### II. Drugs Stimulating Neuromuscular Transmission
These drugs prolong or mimic the effects of ACh, leading to repeated stimulation, continuous contraction, and eventually muscle spasm.

1.  **Acetylcholinesterase Inhibitors (Anticholinesterases)**
    *   **Examples**: **Neostigmine**, **Physostigmine**, **Edrophonium**.
    *   **Mechanism**: By inhibiting **Acetylcholinesterase**, these drugs prevent the rapid degradation of ACh in the [[synaptic cleft]]. The accumulation of ACh results in repeated, prolonged binding to AChRs, causing continuous muscle fiber stimulation.
    *   *Clinical Use*: Frequently used to treat **[[Myasthenia Gravis]]** to artificially boost ACh levels and improve muscle strength.
2.  **Drugs with ACh-like Action**
    *   **Examples**: **Carbamylcholine**, **Methacholine**.
    *   **Mechanism**: These synthetic compounds have structural similarities to ACh and directly bind to and activate Nicotinic acetylcholine receptors. Unlike ACh, they are highly resistant to destruction by Acetylcholinesterase, keeping the muscle in a continuously depolarized state for an extended time.

---

#### III. Other Notable Toxins Affecting the Motor System

*   **Tetanus toxin** (from *Clostridium tetani*): While it initially binds to the presynaptic membrane at the Neuromuscular Junction, it travels via retrograde axonal transport to the spinal cord. There, it blocks the release of inhibitory neurotransmitters (**[[Glycine]]** and **[[Gamma-Aminobutyric Acid|GABA]]**) from inhibitory interneurons (such as Renshaw cells). The loss of inhibition on motor neurons leads to extreme muscular hyperactivity and **spastic paralysis** (e.g., lockjaw).

---

#### Summary of Neuromuscular Pharmacology

| Drug / Toxin | Target Site | Mechanism of Action | Clinical Effect |
| :--- | :--- | :--- | :--- |
| **Hemicholinium** | Presynaptic nerve terminal | Inhibits choline reuptake | Muscle weakness |
| **Botulinum toxin** | Presynaptic vesicles | Cleaves SNARE proteins, blocking ACh release | Flaccid paralysis |
| **Tubocurarine** | Postsynaptic AChR | Competitive antagonist of ACh | Flaccid paralysis |
| **Suxamethonium** | Postsynaptic AChR | Persistent depolarization of motor end plate | Paralysis (Depolarizing) |
| **Neostigmine** | Synaptic cleft | Inhibits Acetylcholinesterase | Continuous contraction / Spasm |
| **Tetanus toxin** | Spinal cord interneurons | Prevents Glycine/GABA release | Spastic paralysis |

---

#### Mnemonic
To remember the mechanisms of postsynaptic NMJ blockers and stimulators, remember the **"3 C's and the D"**:
*   **C**urare = **C**ompetitive antagonist (nondepolarizing).
*   **C**holinesterase inhibitors = **C**ontinuous contraction.
*   **D**ecamethonium / Succinylcholine = **D**epolarizing blocker.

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
