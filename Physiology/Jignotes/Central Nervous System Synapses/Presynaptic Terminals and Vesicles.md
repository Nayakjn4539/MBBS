---
status: pending
tags: []
subject: Physiology
topic: Central Nervous System Synapses
up: 1114
---

# Presynaptic Terminals and Vesicles

### Functional Anatomy of the Presynaptic Terminal

Presynaptic terminals (also referred to as terminal boutons or synaptic knobs) are the specialized, enlarged endings of presynaptic nerve fibers. They form the transmitting portion of a chemical synapse and communicate with the dendrites, soma, or axon of the postsynaptic neuron. 

*   **Quantity:** A single anterior motor neuron can have anywhere from 10,000 to 200,000 minute synaptic knobs on its surface (80-95% on dendrites, 5-20% on the soma).
*   **Synaptic Cleft:** The presynaptic terminal is physically separated from the postsynaptic membrane by a 20-40 nm (200-300 Å) wide gap known as the [[synaptic cleft]], which contains [[extracellular fluid]] and a specialized matrix.

> [!warning] Diagram Alert
> Anatomical structure of a chemical synapse highlighting the presynaptic terminal, synaptic vesicles, active zones, synaptic cleft, and postsynaptic density

### Internal Structures of the Presynaptic Terminal

The interior of the presynaptic terminal contains two primary structures essential for synaptic transmission:

1.  **[[Mitochondria]]:** Present in large numbers, they provide the [[adenosine triphosphate]] (ATP) required to synthesize new [[Neurotransmitter Exocytosis\|neurotransmitter]] molecules and power the local cellular machinery.
2.  **Synaptic Vesicles:** Membrane-enclosed packets that store neurotransmitters. They protect the transmitters from enzymatic degradation in the cytoplasm and allow for regulated, quantal release.

### Types of Synaptic Vesicles

Vesicles are synthesized in the neuronal cell body and transported to the nerve endings via fast axoplasmic transport. They are classified based on their appearance under electron microscopy and their contents:

| Vesicle Type | Contents | Functional Characteristics |
| :--- | :--- | :--- |
| **Small, clear vesicles** | [[Acetylcholine]], [[Glycine]], [[Gamma-Aminobutyric Acid\|GABA]], [[Glutamic acid\|Glutamate]] | Clustered near the synaptic cleft at active zones; undergo rapid [[exocytosis]] in response to local calcium influx. |
| **Small, dense-core vesicles** | [[Catecholamines]] (e.g., [[Epinephrine]], [[Norepinephrine]], [[Dopamine Precursor - Levodopa\|Dopamine]]) | Localized near the membrane; mediate fast to intermediate chemical signaling. |
| **Large, dense-core vesicles** | [[Neuropeptides]] (e.g., Substance P, Enkephalins) | Scattered throughout the presynaptic terminal; release contents from all parts of the terminal, not restricted to active zones. |

### Mechanism of Vesicle Fusion and Transmitter Release

The release of neurotransmitters is highly dependent on the arrival of an [[action potential]] and subsequent calcium influx.

1.  **Depolarization:** Arrival of the action potential depolarizes the presynaptic membrane.
2.  **Calcium Influx:** Voltage-gated calcium channels, which are densely clustered at the active zones, open. The resulting influx of calcium ions triggers the fusion process.
3.  **Docking and Priming:** Synaptic vesicles dock at the active zones and undergo an ATP-dependent priming process to become fusion-competent.
4.  **Exocytosis:** Vesicle fusion with the [[plasma membrane]] and emptying of the contents into the synaptic cleft. 

#### The Molecular Apparatus: The SNARE Complex
Exocytosis is governed by specific membrane proteins that pull the synaptic vesicle and the presynaptic membrane together.

*   **v-SNARE (Vesicle SNARE):** Synaptobrevin (also called VAMP) is embedded in the vesicle membrane.
*   **t-SNAREs (Target SNAREs):** Syntaxin and SNAP-25 are embedded in the target presynaptic plasma membrane.
*   **The Calcium Sensor:** Synaptotagmin is a vesicle-associated protein that acts as the calcium sensor. When calcium ions bind to the cytoplasmic domains of synaptotagmin, it triggers the rapid, zipper-like interaction of the SNARE proteins, causing immediate vesicle fusion.

> **Mnemonic:** To remember the locations of the SNARE proteins:
> *   **V** for **V**esicle: **v**-SNARE = Synaptobre**v**in.
> *   **T** for **T**arget: **t**-SNARE = Syn**t**axin & SNAP-**t**wenty-five.

> [!warning] Diagram Alert
> Molecular mechanism of synaptic vesicle docking, priming, and fusion mediated by the SNARE complex and Synaptotagmin

### Quantal Release and Vesicle Recycling

*   **Quantal Release:** Neurotransmitters are released in discrete packets called quanta. Each synaptic vesicle contains a single quantum (approximately 10,000 molecules of neurotransmitter). The discharge of one vesicle produces a minute depolarizing spike called a miniature endplate potential (mEPP).
*   **Vesicle Recycling:** To prevent depletion of vesicles during high-frequency firing, the membrane is rapidly recovered. 
    *   **Classical Endocytosis:** The vesicle membrane is coated with clathrin, budded off as an [[Receptor-mediated endocytosis|endosome]], uncoated, and refilled with neurotransmitters.
    *   **Kiss-and-run discharge:** A transient fusion pore opens to discharge the transmitter, and the vesicle rapidly reseals and detaches without fully integrating into the presynaptic membrane.

### Clinical Correlates: Neurotoxins affecting the Presynaptic Terminal

Specific bacterial neurotoxins from *Clostridia* severely disrupt presynaptic terminal function by cleaving specific SNARE proteins.

*   **[[Botulinum Toxin]]:** Prevents the release of Acetylcholine at the neuromuscular junction. 
    *   *Mechanism:* Botulinum toxins A and E cleave SNAP-25; Botulinum B cleaves Synaptobrevin.
    *   *Result:* Flaccid paralysis, [[ptosis]], [[dysphagia]].
*   **Tetanus Toxin:** Binds to the presynaptic membrane at the neuromuscular junction, undergoes retrograde axonal transport to the spinal cord, and enters inhibitory interneurons.
    *   *Mechanism:* Cleaves Synaptobrevin, blocking the release of inhibitory neurotransmitters (Glycine and GABA).
    *   *Result:* Unchecked motor neuron firing leading to spastic paralysis and lockjaw.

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
