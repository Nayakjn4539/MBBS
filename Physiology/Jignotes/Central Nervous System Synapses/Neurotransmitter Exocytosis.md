---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1115
---

# Neurotransmitter Exocytosis

### Overview of Neurotransmitter Exocytosis

Neurotransmitter exocytosis is the highly regulated, calcium-dependent process by which a presynaptic neuron releases a [[Neurotransmitter Exocytosis|neurotransmitter]] into the [[synaptic cleft]] to communicate with a postsynaptic neuron or effector organ. This mechanism translates an electrical signal (the [[action potential]]) into a chemical signal.

> [!warning] Diagram Alert
> Flowchart detailing the steps of neurotransmitter exocytosis, starting from the arrival of an action potential to the fusion of synaptic vesicles and release of neurotransmitter into the synaptic cleft

### Functional Anatomy of the Presynaptic Terminal

The presynaptic terminal (or synaptic knob) is specialized for the storage and rapid release of neurotransmitters. Its key components include:
*   **Synaptic Vesicles**: Membrane-bound organelles that store highly concentrated neurotransmitter molecules (e.g., about 10,000 molecules per vesicle for [[acetylcholine]]). 
    *   *Small, clear vesicles* contain classical transmitters (e.g., glutamate, [[Gamma-Aminobutyric Acid|GABA]], acetylcholine).
    *   *Dense-core vesicles* contain [[catecholamines]] or [[neuropeptides]].
*   **Active Zones**: Thickened areas of the presynaptic membrane (dense bars) where synaptic vesicles dock and fuse.
*   **[[Mitochondria]]**: Abundant in the terminal to supply [[adenosine triphosphate]] (ATP) required for neurotransmitter synthesis and vesicular recycling.
*   **Voltage-gated calcium channels**: Concentrated in the presynaptic membrane adjacent to the active zones.

### Sequential Steps of Exocytosis

The release of a neurotransmitter occurs in a fraction of a millisecond (within 200 µs of calcium entry) and follows a precise sequence of biochemical events:

1.  **Depolarization:** The arrival of an action potential depolarizes the presynaptic terminal.
2.  **Calcium Influx:** Depolarization triggers the opening of voltage-gated calcium channels (VGCCs). Because the extracellular calcium concentration is much higher than the intracellular concentration, calcium ions (Ca2+) rapidly rush into the terminal, increasing the local intracellular Ca2+ concentration up to 100-fold.
3.  **Vesicle Mobilization:** Calcium activates calcium-calmodulin-dependent protein kinase, which phosphorylates synapsin proteins. This phosphorylation releases the synaptic vesicles from the [[cytoskeleton]], allowing them to translocate to the active zone.
4.  **Docking and Priming:** Vesicles align closely with the presynaptic membrane at the active zone. This involves the formation of the **SNARE complex**.
5.  **Fusion and Release:** The actual fusion of the vesicle membrane with the presynaptic plasma membrane is triggered when Ca2+ binds to **synaptotagmin** (the calcium sensor protein on the vesicle). This causes a conformational change that forces the membranes to fuse, opening a pore that allows the neurotransmitter to empty into the synaptic cleft via exocytosis.

### The SNARE Complex

The fusion of synaptic vesicles relies heavily on a zipper-like interaction between specific membrane proteins called SNARE proteins. 

| Protein Type | Specific Protein | Location | Function |
| :--- | :--- | :--- | :--- |
| **v-SNARE** | Synaptobrevin (also known as VAMP) | Synaptic vesicle membrane | Interacts with t-SNAREs to pull the vesicle toward the plasma membrane. |
| **t-SNARE** | Syntaxin | Presynaptic plasma membrane | Anchors the complex to the target membrane. |
| **t-SNARE** | SNAP-25 | Presynaptic plasma membrane | Assists syntaxin in forming the target membrane docking site. |
| **Calcium Sensor** | Synaptotagmin | Synaptic vesicle membrane | Binds Ca2+ and triggers the final membrane fusion event. |

> **Mnemonic for SNARE Proteins:** 
> *To catch a neurotransmitter release, you need a **SNARE**!*
> The **VAMP**ire (**VAMP** / synaptobrevin) on the vesicle gets caught by a **Tack** (**syntaxin**) and a **SNAP** (**SNAP-25**) on the target membrane.

### Quantal Release Concept

Neurotransmitters are not released as single molecules but in discrete multimolecular packets called **quanta**.
*   **Miniature Endplate Potentials (mEPPs):** Even at rest, single synaptic vesicles spontaneously fuse with the membrane, releasing one quantum of neurotransmitter. This produces a very small, non-propagated depolarization known as an mEPP (about 0.5 mV in amplitude).
*   **Evoked Release:** An action potential synchronizes the release of many quanta simultaneously (e.g., around 60–200 vesicles at the neuromuscular junction), producing a large postsynaptic potential capable of reaching threshold.

### Vesicle Recycling

To prevent the presynaptic terminal from expanding continuously due to membrane fusion and to maintain a ready supply of vesicles, the vesicular membrane is rapidly recycled:
*   **Classical [[Endocytosis]]:** The empty vesicle membrane is coated by clathrin, which facilitates budding off from the plasma membrane back into the cytoplasm. It sheds the clathrin coat, fuses with an early endosome, and is refilled with neurotransmitter.
*   **Kiss-and-Run Discharge:** In a faster recycling shortcut, the synaptic vesicle fuses just enough to create a small pore, discharges its contents, and immediately reseals without fully collapsing into the plasma membrane.

### Clinical Pathology: Clostridial Neurotoxins

Bacterial toxins from the *Clostridium* genus are zinc endopeptidases that specifically target and cleave SNARE proteins, profoundly disrupting neurotransmitter exocytosis.

*   **[[Botulinum toxin]]:** Cleaves SNAP-25 (Types A and E) or synaptobrevin (Type B) at the neuromuscular junction. This prevents the release of acetylcholine, resulting in **flaccid paralysis** (symptoms include [[ptosis]], [[diplopia]], [[dysphagia]]).
*   **Tetanus toxin:** Retrogradely travels to the spinal cord and cleaves synaptobrevin in presynaptic inhibitory interneurons. This blocks the release of inhibitory transmitters ([[glycine]] and GABA), causing unopposed excitatory signaling and **spastic paralysis** (e.g., lockjaw).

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
