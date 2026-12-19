---
status: pending
tags: []
subject: Physiology
topic: Limbic System
up: 1334
---

# Hippocampus

### Anatomy and Location
The hippocampus is an elongated structure of the cerebral cortex located in the most medial portion of the temporal lobe. It folds medially underneath the brain and then upward into the lower, inside surface of the lateral ventricle. 
* It is a major component of the limbic system.
* One end of the hippocampus abuts the amygdaloid nuclei, and along its lateral border, it fuses with the parahippocampal gyrus.
* The broader term **hippocampal formation** collectively includes the hippocampus, dentate gyrus, subiculum, and parahippocampal gyrus.

### Afferent and Efferent Connections
The hippocampus is a central integrating structure in the [[Papez circuit]], creating an associative linkage between higher cortical areas and lower autonomic/emotional centers.
* **Major Output:** The primary efferent pathway distributing signals from the hippocampus to the rest of the limbic system is the fornix.
* **Connectivity:** It has extensive direct and indirect connections with the Adrenal Gland, [[thalamus]], [[amygdala]], [[septal nuclei]], and mammillary bodies.

> [!warning] Diagram Alert
> flowchart illustrating the neural connections of the hippocampus within the papez circuit

| Connection Pathway | Origin | Destination |
| :--- | :--- | :--- |
| **Major Efferent** | Hippocampus (via fornix) | Mammillary bodies, Anterior thalamus, Hypothalamus |
| **Major Afferent** | Cingulate gyrus (via cingulum) | Hippocampus |
| **Local Afferent** | Entorhinal cortex | Hippocampus |

### Physiological Functions
The hippocampus serves as an intermediate associative region, receiving input from almost any type of sensory experience and routing these signals to initiate appropriate behavioral and memory-based responses.

#### 1. Learning and Memory Consolidation
* **Consolidation:** The most critical function of the hippocampus is the consolidation of [[short-term memory]] into [[long-term memory]]. 
* **Explicit Memory:** It is heavily involved in the retention of **[[explicit memory]]** (or **declarative memory**), which is associated with consciousness and includes factual knowledge (semantic memory) and events (episodic memory).
* **Spatial Memory:** Working in tandem with the medial temporal lobe, it maps the physical environment and supports spatial learning.
* *Note:* The hippocampus is *not* required for **[[implicit memory]]** (or **nondeclarative memory**), such as reflexive motor skills, which rely on the [[basal ganglia]], [[cerebellum]], and reflex pathways instead.

#### 2. Emotional and Behavioral Reactions
* Because it is a heavily connected structure of the limbic system, the hippocampus is involved in the substrates of the brain's reward system alongside the medial forebrain bundle.
* Depending on the exact hippocampal area stimulated, it can initiate disparate behavioral responses, including pleasure, rage, passivity, or an excess sex drive.

### Cellular Physiology: Long-Term Potentiation (LTP)
**[[Long-term potentiation]]** is the primary cellular mechanism underlying memory and synaptic plasticity, and it has been extensively studied in the **Schaffer collaterals** (connections between CA3 and CA1 pyramidal cells within the hippocampus).

1. **Resting State:** [[Glutamic acid|Glutamate]] released from a presynaptic neuron binds to both AMPA receptors and NMDA receptors on the postsynaptic membrane. Normally, only the AMPA receptors conduct $Na^+$ and $K^+$, because the NMDA receptors are blocked by a $Mg^{2+}$ ion plug.
2. **Tetanic Stimulation:** High-frequency stimulation depolarizes the postsynaptic membrane sufficiently to expel the $Mg^{2+}$ plug from the NMDA receptors.
3. **Calcium Influx:** Opening of the NMDA receptors allows a massive influx of $Ca^{2+}$ (along with $Na^+$).
4. **Intracellular Cascade:** The high cytoplasmic $Ca^{2+}$ activates calcium/calmodulin kinase II, protein kinase C, and [[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]].
5. **Synaptic Strengthening:** This cascade phosphorylates existing AMPA receptors (increasing their conductance) and promotes the insertion of new AMPA receptors into the membrane. A retrograde signal (possibly [[nitric oxide]]) may also be released to increase presynaptic glutamate release, structurally solidifying the synapse.

> [!warning] Diagram Alert
> schematic drawing showing the pre and postsynaptic mechanisms of long term potentiation involving ampa and nmda receptors

### Applied Physiology and Clinical Significance

#### Anterograde Amnesia
Bilateral destruction or surgical removal of the hippocampus (historically done to treat severe epilepsy, as in the famous case of **Patient H.M.**) results in **[[anterograde amnesia]]**.
* **Deficit:** Patients lose the capability to store new verbal, symbolic, or factual information (declarative memory) lasting longer than a few minutes, completely blocking the creation of new long-term memories.
* **Spared Function:** Previously stored long-term memories (retrograde memory), short-term working memory, and the ability to learn new motor skills (procedural memory) remain fully intact.

#### Alzheimer Disease
The hippocampus is one of the earliest and most severely degraded structures in **[[Alzheimer's Disease|Alzheimer disease]]**.
* **Pathology:** The disease is characterized by extracellular **amyloid plaques** (containing beta-amyloid peptides) and intracellular **neurofibrillary tangles** (containing hyperphosphorylated tau protein).
* **Impact:** This pathology causes pronounced neuronal loss in the hippocampus, entorhinal cortex, parahippocampal gyri, and subiculum. Clinically, it manifests initially as progressive forgetfulness and short-term memory defects, eventually advancing to an inability to form new long-term memories.

### Mnemonic
To easily recall the structures, features, and clinical correlations of the Hippocampus, remember the acronym **HIPPOCAMPUS**:
**H** - **H**igher learning and cognition
**I** - **I**mplicit memory is spared (if damaged)
**P** - **P**apez circuit component
**P** - **P**lasticity via Long-Term Potentiation (LTP)
**O** - **O**utput occurs via the Fornix
**C** - **C**onsolidation of short-term memory to long-term memory
**A** - **A**nterograde amnesia results from bilateral lesions
**M** - **M**edial temporal lobe location
**P** - **P**yramidal cells (specifically CA1 and CA3 regions)
**U** - **U**nderneath the brain / folds into the lateral ventricle
**S** - **S**patial navigation and memory mapping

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
