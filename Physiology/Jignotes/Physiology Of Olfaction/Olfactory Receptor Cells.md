---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1484
---

# Olfactory Receptor Cells

### Anatomy and Location of Olfactory Receptor Cells

The olfactory receptor cells (also known as olfactory sensory neurons) are specialized cells responsible for the sense of smell, located in the [[olfactory epithelium]]. This yellowish-pigmented mucous membrane covers an area of about 10 cm² in the roof of the [[nasal cavity]], near the nasal septum in humans. 

The olfactory epithelium is a unique area where the [[central nervous system]] is in close contact with the external environment, and it contains three major types of cells:

| Cell Type | Primary Function | Clinical/Physiological Significance |
| :--- | :--- | :--- |
| **Olfactory Sensory Neurons** | Primary receptors responsible for olfactory transduction. | True bipolar neurons derived from the central nervous system. There are approximately 100 million of these cells in humans. |
| **Supporting Cells** (Sustentacular Cells) | Secrete mucus to provide the optimal ionic and molecular environment for odor detection. | The mucus contains odorant-binding proteins that facilitate the diffusion of odorants to the receptors. |
| **Basal Stem Cells** | Act as progenitors for new olfactory receptor cells. | Allow continuous regeneration of olfactory neurons, replacing those damaged by environmental exposure. |

> [!warning] Diagram Alert
> Cross-section of the olfactory epithelium showing the arrangement of olfactory sensory neurons, supporting cells, and basal stem cells

### Morphology of the Olfactory Sensory Neuron

The olfactory sensory neuron is a classic bipolar neuron that possesses two distinct ends:
*   **The Mucosal End (Dendrite):** A short, thick dendrite projects into the nasal cavity and terminates in a specialized knob. From this knob, 4 to 25 olfactory cilia (hairs) protrude into the overlying mucus layer. These cilia, which measure 0.3 µm in diameter and up to 200 µm in length, form a dense mat and serve as the actual receptor surface reacting to odorants.
*   **The Central End (Axon):** The opposite end is a fine, unmyelinated axon. These axons bundle together to form olfactory nerve filaments (collectively making up the olfactory nerve or cranial nerve I). They pierce through the perforations of the cribriform plate of the ethmoid bone to enter the cranial cavity and synapse in the [[olfactory bulb]].

### Lifespan and Regeneration

Unlike most neurons in the mammalian [[Examination of the Newborn#Nervous System|nervous system]], olfactory sensory neurons have a very short lifespan, surviving for only about 1 to 2 months. They continuously degenerate and are replaced by new neurons that differentiate and proliferate from the basal stem cells located at the base of the olfactory epithelium. 

### Mechanism of Olfactory Signal Transduction

Humans can discriminate over 1 million distinct odors, owing to approximately 400 functional olfactory genes that code for different odorant receptors. Every odorant receptor is a G-protein-coupled receptor (GPCR). The process of converting a chemical odor into an electrical signal ([[sensory transduction]]) follows a precise biochemical cascade:

1.  **Binding:** Odorant molecules dissolve in the mucus and bind to specific odorant receptors on the olfactory cilia.
2.  **G-Protein Activation:** The binding induces a conformational change, causing the associated G-protein subunits (α, β, γ) to dissociate.
3.  **Second Messenger Production:** The alpha (α) subunit activates the membrane-bound enzyme adenylyl cyclase, which converts intracellular [[Adenosine Triphosphate|ATP]] into cyclic adenosine monophosphate ([[Adenylyl Cyclase-cAMP System\|cAMP]]).
4.  **Ion Channel Opening:** cAMP acts as a second messenger to open cyclic nucleotide-gated cation channels in the ciliary membrane.
5.  **Depolarization:** The opening of these channels allows a massive influx of sodium ions (Na+) and calcium ions (Ca2+) into the cell. 
6.  **Action Potential Generation:** This inward positive current produces a depolarizing [[receptor potential]]. The influx of Ca2+ further opens Ca2+-activated chloride channels, amplifying the depolarization (since intracellular Cl- is unusually high in these cells). If the threshold potential is reached, an [[action potential]] is fired down the olfactory nerve to the central nervous system.

> **Mnemonic for Olfactory Transduction:**
> **O**h **M**y **G**oodness, **A**nother **C**razy **S**mell!
> * **O**dorant binds
> * **M**ucus dissolves it
> * **G**-protein activates
> * **A**denylyl cyclase converts ATP
> * **c**AMP increases
> * **S**odium/Calcium channels open (Depolarization!)

> [!warning] Diagram Alert
> Biochemical cascade of olfactory signal transduction showing an odorant binding to a GPCR, cAMP generation, and cation channel opening

### Synaptic Connections in the Olfactory Bulb

Once an action potential is generated, the signal travels to the olfactory bulb. 
*   **Olfactory Glomeruli:** Within the bulb, the axons of the olfactory sensory neurons synapse on the primary dendrites of mitral cells and tufted cells to form spherical structures called olfactory glomeruli.
*   **Receptor Specificity:** Each olfactory sensory neuron expresses only *one* of the 400 functional odorant receptor types. Notably, all neurons expressing the same receptor type converge and project to only one or two specific olfactory glomeruli. This creates a highly distinct, two-dimensional spatial map in the olfactory bulb that is unique to specific odorants.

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
