---
status: pending
tags: []
subject: Physiology
topic: Neuromuscular Transmission
up: 103
---

# Acetyl choline formation

### Synthesis and Storage of [[Acetylcholine]]

*   **Vesicle Generation:** Small synaptic vesicles (about 40 nanometers in diameter) are initially produced by the [[Golgi apparatus]] within the soma (cell body) of the motor neuron. They are then transported down the core of the axon by axoplasm streaming to the nerve terminal at the neuromuscular junction. A single motor end plate contains roughly 300,000 of these vesicles.
*   **Enzymatic Synthesis:** Acetylcholine is actively synthesized in the cytosol of the presynaptic nerve terminal.
    *   **Reaction:** Choline combines with Acetyl-CoA.
    *   **Catalyst:** This metabolic reaction is catalyzed by the enzyme choline acetyltransferase.
*   **Vesicular Storage:** Immediately after synthesis, Acetylcholine is actively transported from the cytoplasm into the interior of the synaptic vesicles, where it is stored in a highly concentrated form. Each vesicle holds approximately 10,000 molecules of Acetylcholine.

### Release of Acetylcholine

The release of this neurotransmitter is a highly coordinated sequence triggered by an electrical impulse:

1.  **Action Potential Arrival:** When an [[action potential]] reaches the presynaptic terminal, it causes localized membrane depolarization.
2.  **Calcium Influx:** Depolarization triggers the opening of abundant voltage-gated calcium channels clustered near dense bars on the neural membrane. The concentration of calcium ions inside the terminal increases roughly 100-fold.
3.  **Vesicle Mobilization:** [[Calcium]] activates Ca2+-calmodulin-dependent protein kinase, which phosphorylates synapsin proteins. This action breaks the bonds anchoring the synaptic vesicles to the local [[cytoskeleton]].
4.  **Docking and Exocytosis:** The freed vesicles mobilize to the active zones of the presynaptic membrane, dock at release sites, and fuse with the neural membrane. The contents are emptied into the [[synaptic cleft]] via [[exocytosis]]. Normally, a single action potential causes the synchronous release of about 60 to 125 vesicles.

### Fate and Recycling of Acetylcholine

To prevent continuous muscle re-excitation, the neurotransmitter must be rapidly cleared from the synaptic cleft:

*   **Enzymatic Degradation:** Within a few milliseconds, Acetylcholine is rapidly hydrolyzed by the enzyme acetylcholinesterase (anchored in the local connective tissue and basal lamina) into an acetate ion and choline.
*   **Choline Reuptake:** The liberated choline is actively reabsorbed back into the presynaptic nerve terminal via a sodium-dependent choline transporter. This recycled choline is reused to synthesize new Acetylcholine.
*   **Vesicle Recycling:** To replenish the vesicle pool, contractile proteins in the nerve ending, primarily clathrin, gather at the membrane to form coated pits. Within 20 seconds, these pits pinch off into the interior, forming new empty vesicles ready to be refilled with Acetylcholine.

### Summary of Key Components in Acetylcholine Metabolism

| Component | Description / Function |
| :--- | :--- |
| **Acetyl-CoA** | Coenzyme precursor providing the acetyl group for synthesis |
| **Choline** | Precursor actively transported into the nerve terminal via reuptake |
| **Choline acetyltransferase** | Intracellular enzyme catalyzing the synthesis of Acetylcholine |
| **Acetylcholinesterase** | Extracellular enzyme in the synaptic cleft that degrades Acetylcholine |
| **Synapsin** | Protein anchoring vesicles to the cytoskeleton prior to calcium influx |
| **Clathrin** | Protein responsible for forming coated pits during vesicle recycling |

> [!warning] Diagram Alert
> diagram showing a presynaptic nerve terminal at the neuromuscular junction, illustrating the synthesis of acetylcholine, its storage in vesicles, calcium-mediated exocytosis, and the recycling of choline via acetylcholinesterase

*Mnemonic for Acetylcholine Synthesis:*
**C**ats **A**re **C**ute **T**oo!
**C**holine + **A**cetyl-CoA + **C**holine acetyl**T**ransferase = Acetylcholine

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
