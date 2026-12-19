---
status: pending
tags: []
subject: Physiology
topic: Neuromuscular Transmission
up: 104
---

# Mechanism of Acetylcholine Secretion

### Mechanism of [[Acetylcholine]] Secretion at the Neuromuscular Junction

#### 1. Synthesis and Storage of Acetylcholine (ACh)
*   **Vesicle Formation:** Small synaptic vesicles (about 40 nm in size) are formed by the [[Golgi apparatus]] in the cell body of the motor neuron within the spinal cord. They are transported via fast axoplasmic transport to the presynaptic terminal. A single motor end plate contains about 300,000 of these vesicles.
*   **Enzymatic Synthesis:** Acetylcholine is synthesized in the cytoplasm of the nerve terminal from choline and [[Acetyl-CoA carboxylase|acetyl-CoA]], catalyzed by the enzyme choline acetyltransferase.
*   **Vesicular Storage:** Once synthesized, ACh is rapidly actively transported into the synaptic vesicles via a vesicle-associated transporter (VAT). Each vesicle stores a highly concentrated packet (or quantum) of about 10,000 acetylcholine molecules. 

#### 2. Sequence of Events in Acetylcholine Release
The release of acetylcholine into the [[synaptic cleft]] is a highly orchestrated, calcium-dependent process that occurs in the following sequential steps:

1.  **Arrival of Nerve Impulse:** An [[action potential]] travels down the motor neuron and reaches the presynaptic terminal, causing depolarization of the terminal membrane.
2.  **Calcium Influx:** Depolarization opens localized voltage-gated calcium channels situated on the neural membrane adjacent to linear structures called dense bars. The intracellular calcium concentration inside the terminal increases roughly 100-fold.
3.  **Vesicle Mobilization:** The influx of calcium ions activates Ca2+-calmodulin-dependent protein kinase, which phosphorylates synapsin proteins. This phosphorylation detaches the synaptic vesicles from the [[cytoskeleton]], allowing them to move toward the active zones of the presynaptic membrane.
4.  **Docking and Priming:** Vesicles approach the membrane at the active zones. The fusion process requires the interaction of SNARE proteins. The vesicular SNARE (synaptobrevin or VAMP) interacts with the target membrane SNAREs (syntaxin and SNAP-25) to securely dock and prime the vesicle.
5.  **Exocytosis:** A specialized calcium-sensing protein on the vesicle, synaptotagmin, binds the incoming calcium ions. This triggers a conformational change that causes the vesicle membrane to fuse with the neural membrane, expelling its contents into the synaptic space via [[exocytosis]]. Normally, about 60 to 125 vesicles rupture with each action potential.

> [!warning] Diagram Alert
> Neuromuscular junction highlighting the active zone, voltage-gated calcium channels, dense bars, and the interaction of SNARE proteins during vesicle exocytosis

#### 3. The Concept of Quantal Release
*   **Definition:** Acetylcholine is not released as single molecules, but in discrete multi-molecular packets called **quanta**. One quantum corresponds to the release of the contents of a single synaptic vesicle (~10,000 ACh molecules).
*   **Miniature End Plate Potential (MEPP):** At rest, spontaneous exocytosis of a single vesicle occurs occasionally, causing a minute depolarization (about 0.5 mV) at the motor end plate known as a miniature end plate potential.
*   **End Plate Potential (EPP):** When an action potential triggers the synchronous release of multiple quanta (60–200 vesicles), their individual depolarizing effects summate to create a large [[end plate potential]] (up to 50–75 mV). This EPP easily surpasses the threshold to initiate a muscle action potential.

#### 4. Termination of Acetylcholine Action
The brief action of ACh (lasting a few milliseconds) is critical to prevent continuous, uncontrolled muscle excitation:
*   **Enzymatic Degradation:** ACh is rapidly hydrolyzed into acetate and choline by the enzyme acetylcholinesterase, which is densely concentrated and anchored in the basal lamina of the synaptic cleft (specifically within the subneural clefts).
*   **Reuptake:** The resulting choline is actively pumped back into the presynaptic terminal by a Na+-dependent choline transporter (CHT) to be recycled and used for the synthesis of new acetylcholine.

#### 5. Applied Physiology: Blockade of Transmitter Release
Certain toxins and diseases directly target the mechanisms of acetylcholine secretion:

| Pathology / Toxin | Mechanism of Action | Clinical Effect |
| :--- | :--- | :--- |
| **[[Botulinum toxin]]** | Cleaves presynaptic SNARE proteins (e.g., SNAP-25, synaptobrevin), preventing vesicle fusion and exocytosis. | Flaccid paralysis, muscle weakness. |
| **Lambert-Eaton syndrome** | Autoantibodies destroy or block the voltage-gated calcium channels in the presynaptic terminal, decreasing calcium influx. | Muscle weakness that briefly improves with repeated muscle use. |
| **Hemicholinium** | Blocks the Na+-dependent choline transporter, preventing the reuptake of choline. | Depletes ACh stores, leading to transmission failure. |
| **Tetanus toxin** | Travels retrograde to spinal cord; cleaves synaptobrevin in inhibitory interneurons (blocking GABA/Glycine release). | Spastic paralysis, lockjaw. |

***

**Mnemonic to remember the steps of Acetylcholine Secretion:**
**"A Cat Visits Every Room"**
*   **A** - **A**ction potential arrives
*   **C** - **C**alcium channels open & influx
*   **V** - **V**esicles mobilize (Synapsin) and dock (SNAREs)
*   **E** - **E**xocytosis of ACh
*   **R** - **R**ecycling of choline (Acetylcholinesterase cleavage)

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
