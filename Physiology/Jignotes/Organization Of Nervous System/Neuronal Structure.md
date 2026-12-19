---
status: pending
tags: []
subject: Physiology
topic: Organization Of Nervous System
up: 1106
---

# Neuronal Structure

### Structure of a Neuron

The [[neuron]] (or nerve cell) is the fundamental structural and functional working unit of the [[central nervous system]] and [[peripheral nervous system]]. Humans have approximately 80 to 100 billion neurons in the central nervous system. As excitable cells, they are uniquely designed to receive, integrate, and transmit electrical and chemical signals. 

> [!warning] Diagram Alert
> structure of a typical multipolar neuron showing the soma dendrites axon hillock initial segment axon myelin sheath nodes of ranvier and terminal buttons

#### 1. Cell Body (Soma or Perikaryon)
The cell body is the metabolic and genetic center of the neuron. It can be round, stellate, pyramidal, or uniform in shape.
*   **Nucleus:** Centrally or eccentrically placed; contains the genetic material (DNA) and a prominent nucleolus.
*   **Cytoplasm:** Contains standard cell organelles like [[mitochondria]], [[Cytoplasm and its organelles|smooth endoplasmic reticulum]], and a prominent [[Golgi apparatus]].
*   **Nissl Bodies:** These are stacks of modified rough endoplasmic reticulum containing RNA, which act as the primary biosynthetic apparatus for protein synthesis. *Note: They are present throughout the soma and proximal dendrites but are conspicuously absent in the axon and axon hillock.*
*   **Cytoskeleton:** Composed of [[microtubules]] and neurofilaments that provide structural support and facilitate intracellular transport.

#### 2. Dendrites
Dendrites are multiple, small, highly branched processes extending outward from the soma.
*   **Function:** Act as the primary receptive surfaces of the neuron to receive incoming synaptic information. They produce graded potentials and conduct them toward the soma.
*   **Dendritic Spines:** Minute mushroom- or lollipop-shaped projections that drastically increase the surface area available for synaptic contact.
*   **Organelles:** Proximal dendrites contain Nissl granules and Golgi apparatus, while distal branches mostly contain microtubules and [[microfilaments]].

#### 3. Axon
The axon (axis cylinder) is a single, long, tubular extension that conducts signals away from the cell body to target organs or other neurons.
*   **Axon Hillock:** The thickened, cone-shaped region of the soma where the axon originates.
*   **Initial Segment:** The first portion of the axon immediately following the axon hillock. It possesses the highest density of voltage-gated sodium channels and is the principal site where propagated [[Action Potential|action potentials]] are generated.
*   **Axolemma & Axoplasm:** The plasma membrane of the axon is the axolemma, and its interior cytoplasm is the axoplasm. The axoplasm lacks Nissl bodies and a Golgi apparatus, meaning the axon is completely dependent on the cell body for protein synthesis.
*   **Terminal Boutons (Synaptic Knobs):** The axon divides at its distal end into multiple presynaptic terminals. These enlarged endings contain mitochondria and synaptic vesicles packed with neurotransmitters for chemical signaling across the [[synaptic cleft]].

#### 4. Myelin Sheath
Many peripheral and central axons are surrounded by a lipid-rich, insulating layer called the myelin sheath.
*   **Formation:** Formed by [[Leprosy|Schwann cells]] in the peripheral nervous system and oligodendrocytes in the central nervous system.
*   **Nodes of Ranvier:** The myelin sheath is not continuous; it has periodic microscopic gaps known as the Nodes of Ranvier. The axonal membrane is exposed to the extracellular fluid at these nodes, which allows for rapid [[saltatory conduction]] (the jumping of action potentials from node to node).

---

### Classification of Neurons

Neurons are incredibly diverse and can be classified based on their structural processes, function, length, or shape.

| Classification Type | Subtypes & Description | Examples / Location |
| :--- | :--- | :--- |
| **Structural (By Processes)** | **Multipolar:** One axon, multiple dendrites. <br>**Bipolar:** One axon, one dendrite.<br>**Unipolar (Pseudounipolar):** A single process splits into central and peripheral branches. | Most neurons in the brain and spinal cord. <br>[[Retina]], inner ear.<br>[[Dorsal root ganglion]] (primary sensory neurons). |
| **Functional** | **Sensory (Afferent):** Carry impulses to the CNS.<br>**Motor (Efferent):** Carry impulses to muscles/glands.<br>**Interneuron:** Connect neurons within the CNS. | Cutaneous receptors.<br>[[Alpha motor neurons]].<br>Spinal association neurons. |
| **By Axon Length** | **Golgi Type I:** Long axons.<br>**Golgi Type II:** Short axons for local circuitry. | Corticospinal tract neurons.<br>Cortical interneurons. |
| **By Shape** | **Pyramidal, Fusiform, Stellate** | Pyramidal cells of the hippocampus, Purkinje cells of the cerebellum. |

---

### Axonal Transport Systems

Because the axon lacks the machinery to synthesize its own proteins, vital materials must be actively transported along the microtubules between the soma and the terminal boutons.

| Type of Transport | Direction & Motor Protein | Speed & Cargo | Clinical Significance |
| :--- | :--- | :--- | :--- |
| **Anterograde (Orthograde)** | From cell body $\rightarrow$ nerve terminal.<br>Motor Protein: **Kinesin** | **Fast:** 400 mm/day (transports synaptic vesicles, neurotransmitters).<br>**Slow:** 0.5 - 2 mm/day (transports soluble proteins and cytoskeletal elements). | Essential for delivering functional molecules to the synapse. |
| **Retrograde** | From nerve terminal $\rightarrow$ cell body.<br>Motor Protein: **Dynein** | **Fast:** ~200 mm/day (transports worn-out organelles, neurotrophins, and nerve growth factor). | Used by certain pathogens (e.g., [[Rabies virus]], Chickenpox virus, and Tetanus toxin) to hijack the nerve and reach the CNS. |

**Mnemonic for Axonal Transport Motor Proteins:**
*   **K**inesin **K**icks out (Anterograde - away from the soma)
*   **D**ynein **D**rags in (Retrograde - toward the soma)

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
