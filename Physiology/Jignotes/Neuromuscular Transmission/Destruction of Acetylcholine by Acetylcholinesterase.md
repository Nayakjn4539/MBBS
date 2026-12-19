---
status: pending
tags: []
subject: Physiology
topic: Neuromuscular Transmission
up: 107
---

# Destruction of Acetylcholine by Acetylcholinesterase

**Overview of the Process**
At the neuromuscular junction, the transmission of a nerve impulse relies on the release of [[Acetylcholine]] (ACh) into the [[synaptic cleft]] to trigger an [[action potential]] in the postsynaptic muscle fiber. To ensure precise and graded [[Mechanism of Skeletal Muscle Contraction|muscle contraction]], the action of ACh must be very brief. This rapid termination is primarily executed by the highly efficient enzyme Acetylcholinesterase (AChE).

**Localization of Acetylcholinesterase**
*   The enzyme is found in extremely high concentrations within the synaptic space (or synaptic cleft).
*   It is physically anchored to the spongy layer of fine connective tissue (the basal lamina) that fills the narrow gap between the presynaptic nerve terminal and the postsynaptic muscle membrane (motor end plate).

> [!warning] Diagram Alert
> mechanism of acetylcholine breakdown by acetylcholinesterase in the synaptic cleft and choline reuptake

**Mechanisms of Acetylcholine Removal**
The rapid clearance of ACh from the synaptic cleft occurs via two distinct mechanisms:
1.  **Enzymatic Degradation (Primary Mechanism):** Within a few milliseconds of its release, Acetylcholinesterase hydrolyzes the Acetylcholine molecule, splitting it into an acetate ion and choline. 
2.  **Diffusion (Secondary Mechanism):** A very small amount of ACh simply diffuses out of the synaptic space into the surrounding interstitial fluid, where it is no longer available to act on the muscle fiber membrane.

**The Choline Recycling Process**
*   Following the enzymatic cleavage, the resulting acetate ion diffuses away.
*   The choline molecule is actively transported back into the presynaptic nerve terminal via a Na+-dependent choline transporter.
*   Once inside the axoplasm of the terminal, the choline is reused to synthesize new Acetylcholine by combining with Acetyl-CoA. This crucial resynthesis is catalyzed by the enzyme choline acetyltransferase.

**Physiological Significance**
*   **Prevention of Tetanic Spasm:** The rapid destruction of ACh ensures that the neurotransmitter only remains in the synaptic space for a few milliseconds. This duration is just long enough to excite the muscle fiber once per nerve impulse.
*   **Facilitation of Repolarization:** Rapid clearance allows the muscle membrane to recover from its initial action potential, preventing continued, uncontrolled muscle re-excitation. This cycle of rapid excitation followed by immediate clearance ensures smooth and coordinated voluntary movements.

**Clinical and Pharmacological Applications**
Certain drugs and toxins target Acetylcholinesterase, significantly altering neuromuscular transmission:

| Drug/Toxin Class | Mechanism of Action | Clinical Consequence | Examples |
| :--- | :--- | :--- | :--- |
| **Reversible Anticholinesterases** | Temporarily inhibit Acetylcholinesterase, preventing the breakdown of ACh and allowing it to accumulate in the synaptic cleft. | Prolongs the [[end plate potential]]. Used therapeutically to overcome the loss of receptors in [[Myasthenia gravis]]. | Neostigmine, Physostigmine, Edrophonium |
| **Irreversible Anticholinesterases** | Permanently bind and deactivate Acetylcholinesterase. | Causes continuous, toxic stimulation of the muscle fiber, leading to fatal muscle spasms and respiratory paralysis. | Organophosphates (found in nerve gases and insecticides) |

*Mnemonic for the Fate of Acetylcholine:*
Remember the acronym **A-C-E**:
*   **A**cetylcholine is broken down by
*   **C**holinesterase into
*   **E**xtracted components (Acetate ion + recycled Choline)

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
