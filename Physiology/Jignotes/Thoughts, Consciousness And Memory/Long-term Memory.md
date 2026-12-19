---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1396
---

# Long-term Memory

### **Overview of Long-Term Memory**
Long-term memory is the retention and storage of learned information and experiences that can be recalled weeks, months, or years later. It is established through the structural and chemical alteration of [[Parallel Fibers#Synaptic Connections|synaptic connections]], a process requiring gene activation and protein synthesis. 

### **Consolidation of Memory**
For a [[short-term memory]] to be converted into a long-term memory, it must undergo **consolidation**.
*   **Timeframe:** Requires 5 to 10 minutes for minimal consolidation and 1 hour or more for strong consolidation.
*   **Molecular Requirements:** Repeated activation of a memory trace initiates chemical, physical, and anatomical changes in synapses, which requires the synthesis of [[Transcription\|messenger RNA]] (mRNA) and [[Protein|proteins]].
*   **Codification:** During consolidation, new memories are codified and compared with older, similar memories. Information is not stored randomly; it is placed in direct association with related memories to facilitate future recall or "searching".
*   **Disruption:** A sudden, strong sensory impression followed by a brain concussion, deep general anesthesia, or electroshock therapy can prevent consolidation, leading to the loss of that memory.

### **Classification of Long-Term Memory**

Long-term memory can be broadly classified into two physiological categories based on whether it involves conscious awareness:

| Feature | [[Explicit Memory]] (Declarative) | [[Implicit Memory]] (Non-declarative) |
| :--- | :--- | :--- |
| **Definition** | Memory associated with conscious awareness and factual knowledge. | Memory for reflexive motor or perceptual skills; does not involve conscious awareness. |
| **Subtypes** | **1. Episodic memory:** Memories for events.<br>**2. Semantic memory:** Memories for facts (words, rules, language). | **1. Priming:** Facilitation of recognition of words/objects.<br>**2. Procedural memory:** Skills and habits.<br>**3. Associative learning:** Classical and operant conditioning.<br>**4. Nonassociative learning:** Habituation and sensitization. |
| **Brain Regions Involved** | [[Hippocampus]], medial temporal lobes, neocortex. | Neocortex, striatum, [[amygdala]], [[cerebellum]], reflex pathways. |
| **Recall Method** | Conscious effort and attention. | Automatic, habitual, or reflexive performance. |

### **Brain Areas Responsible for Memory Processing & Storage**
*   **Hippocampus and Medial Temporal Lobe:** Critical for the formation and consolidation of long-term declarative memories. However, once consolidation is complete, the hippocampus is *not* required for subsequent retrieval. 
*   **Neocortex:** The permanent storage site for long-term memories. Memories are stored in relevant cortical areas (e.g., visual memories in the visual cortex, auditory memories in the [[Cochlea|auditory cortex]]).
*   **Nucleus Basalis of Meynert:** Provides major cholinergic projections to the neocortex and hippocampus. [[Acetylcholine]] is a major transmitter required for learning and memory.

### **Neural and Biochemical Mechanisms of Memory**
The transition of memory into permanent storage relies on synaptic plasticity, primarily driven by **[[Long-term potentiation]] (LTP)**. 

#### **Mechanism of Long-Term Potentiation (LTP)**
LTP is a long-lasting facilitation of transmission in neural pathways following a brief period of high-frequency stimulation. It is best studied in the Schaffer collaterals connecting CA3 pyramidal cells to CA1 pyramidal cells in the hippocampus.

1.  **[[Glutamic acid|Glutamate]] Release:** High-frequency stimulation causes the presynaptic neuron to release large amounts of glutamate.
2.  **Receptor Binding:** Glutamate binds to both **AMPA receptors** and **NMDA receptors** on the postsynaptic membrane.
3.  **AMPA Activation:** Na+ and K+ flow through the AMPA receptors, causing initial depolarization.
4.  **Relief of Magnesium Block:** At resting membrane potential, the NMDA receptor channel is blocked by a magnesium ion (Mg2+). The depolarization caused by the AMPA receptors expels the Mg2+ block.
5.  **Calcium Influx:** The unblocked NMDA receptors allow an influx of [[calcium]] (Ca2+) and Na+ into the postsynaptic neuron.
6.  **Kinase Activation:** The rise in intracellular Ca2+ activates multiple kinases, including **Ca2+/calmodulin kinase II**, **protein kinase C**, and **[[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]]**.
7.  **Postsynaptic Changes:** These kinases phosphorylate existing AMPA receptors (increasing their conductance) and trigger the insertion of more AMPA receptors into the synaptic membrane from cytoplasmic storage sites.
8.  **Retrograde Signaling:** A retrograde chemical signal, highly suspected to be **[[nitric oxide]] (NO)**, diffuses back to the presynaptic neuron to produce a long-term increase in the quantal release of glutamate.

> [!warning] Diagram Alert
> mechanism of long-term potentiation (LTP) showing glutamate release, AMPA receptor depolarization, relief of Mg2+ block on NMDA receptors, calcium influx, kinase activation, and retrograde nitric oxide signaling

### **Clinical Aspects and Pathophysiology**

#### **1. Amnesic Syndromes**
*   **[[Retrograde Amnesia]]:** The loss of memory for events immediately preceding a brain trauma, concussion, or electroshock therapy. It occurs because the traumatic event interrupts the process of consolidation. Remote, well-consolidated memories remain intact.
*   **[[Anterograde Amnesia]]:** The inability to create new declarative long-term memories. This is classically seen after bilateral lesions or surgical removal of the hippocampus and medial temporal lobes. Patients maintain working memory and remote pre-lesion memories but cannot form new explicit memories. 
    *   *Classic Case of HM:* A patient who underwent bilateral surgical removal of the amygdala, hippocampal formation, and parts of the temporal cortex to treat severe epilepsy. His working memory and procedural memory remained intact, but he suffered devastating anterograde amnesia.

#### **2. [[Alzheimer's Disease]]**
*   **Pathology:** Characterized by premature aging of the brain with a specific loss of cholinergic neurons projecting from the nucleus basalis of Meynert. 
*   **Histology:** Features extracellular **amyloid plaques** (composed of beta-amyloid peptides) and intracellular **neurofibrillary tangles** (composed of hyperphosphorylated tau protein).
*   **Symptoms:** Pronounced neuronal loss in the hippocampus and entorhinal cortex leads to an amnesic type of memory impairment, particularly the inability to form or retain new long-term memories.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
