---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 97
---
### Autonomic Ganglia

Autonomic ganglia are aggregations of neuronal cell bodies situated outside the [[central nervous system]] (CNS) that act as relay stations for the [[autonomic nervous system]]. They transmit impulses to smooth muscles, cardiac muscle, and glands. 

The autonomic pathway consists of two neurons:
*   **Preganglionic neurons**: Cell bodies located within the CNS. Their axons (typically myelinated) travel to the ganglia.
*   **Postganglionic neurons**: Cell bodies located within the autonomic ganglia. Their axons (typically unmyelinated) innervate the target effector organs.

> [!warning] Diagram Alert
> Histological section of an autonomic ganglion showing scattered multipolar neurons with eccentric nuclei and an incomplete layer of satellite cells amidst scattered nerve fibers

---

### Histological Features of Autonomic Ganglia

The microscopic architecture of autonomic ganglia (typically studied using a sympathetic ganglion as a prototype) has several defining characteristics on standard H&E staining:

#### 1. Neuronal Cell Bodies (Somas)
*   **Type and Distribution**: The neurons are **multipolar neurons** that are scattered irregularly throughout the ganglion rather than being arranged in distinct clusters.
*   **Shape and Size**: They appear irregular in shape due to their numerous dendritic processes. They are generally more uniform in size compared to the neurons of a spinal ganglion.
*   **Nucleus**: The nucleus is typically **eccentrically placed** (pushed to the periphery of the soma), large, and pale-staining (vesicular) with a prominent nucleolus. Occasional binucleate cells may be seen.
*   **Cytoplasm**: Contains prominent Nissl bodies (granular basophilic material) since these neurons actively synthesize catecholamines or acetylcholine. In older individuals, brownish lipofuscin pigment (a wear-and-tear pigment) commonly accumulates in the cytoplasm.

#### 2. Supportive Cells
*   **Satellite cells**: Also known as capsular cells, these are small, flat supporting cells that surround the neuronal cell bodies. 
*   **Incomplete Capsule**: Unlike sensory ganglia, the layer of satellite cells in autonomic ganglia is **incomplete** or ill-defined. This discontinuity occurs because the neurons are multipolar (their numerous processes pierce the capsule) and because active synapses occur directly on the cell bodies within the ganglion.

#### 3. Nerve Fibers
*   **Arrangement**: Nerve fibers form a diffuse, irregular network running between and separating the scattered neurons. They are not grouped into distinct, thick bundles.
*   **Myelination**: The fibers represent a mix of myelinated preganglionic axons entering the ganglion and unmyelinated postganglionic axons leaving it. The majority of the intrinsic fibers are unmyelinated.
*   **Schwann cells**: Flattened nuclei visible along the peripheral nerve fibers belong to Schwann cells providing structural support and myelination.

#### 4. Stroma
*   **Connective tissue capsule**: The entire ganglion is enclosed by an irregular connective tissue capsule which is generally thinner and less well-defined than that of a spinal ganglion.
*   Fine connective tissue septa containing fibrocytes and small [[blood vessels]] (capillaries and venules) penetrate the ganglion.

---

### Mnemonic for Autonomic Ganglion Histology

To remember the key histological identifiers, use the mnemonic **"M-E-S-S"**:
*   **M** - **Multipolar neurons**
*   **E** - **Eccentric nucleus**
*   **S** - **Scattered arrangement** (neurons and fibers are not clustered)
*   **S** - **Satellite cells** form an incomplete layer

---

### Classification and Examples

Autonomic ganglia are broadly divided into two functional categories:

#### Sympathetic ganglia
*   **Paravertebral ganglia**: Form the sympathetic chain (e.g., superior cervical ganglion, stellate ganglion).
*   **Prevertebral ganglia**: Situated anterior to the vertebral column, closely associated with the abdominal aorta (e.g., celiac ganglion, superior mesenteric ganglion, inferior mesenteric ganglion, aorticorenal ganglion).
*   **[[Adrenal medulla]]**: Functions as a modified sympathetic ganglion where the postganglionic cells (chromaffin cells) release hormones directly into the bloodstream.

#### Parasympathetic ganglia
*   **Cranial Ganglia**: Four distinct ganglia in the head and neck: 
    1.  [[Ciliary ganglion]]
    2.  [[Pterygopalatine ganglion]]
    3.  [[Submandibular ganglion]]
    4.  [[Otic ganglion]]
*   **Terminal Ganglia**: Located within or very close to the walls of the target organs (e.g., myenteric plexus of Auerbach and submucosal plexus of Meissner in the gastrointestinal tract).

---

### Comparison: Sensory Ganglion vs. Autonomic Ganglion

| Histological Feature | Sensory Ganglion (e.g., Dorsal Root Ganglion) | Autonomic Ganglion (e.g., Sympathetic Ganglion) |
| :--- | :--- | :--- |
| **Neuron Type** | Pseudounipolar neurons | Multipolar neurons |
| **Arrangement of Neurons** | Grouped in distinct clusters at the periphery | Scattered randomly throughout the ganglion |
| **Nucleus Position** | Centrally placed | Eccentrically placed |
| **Satellite cells** | Form a complete, well-defined capsule | Form an incomplete, ill-defined capsule |
| **Nerve Fibers** | Grouped in thick, distinct bundles (tracts) | Scattered irregularly among the neurons |
| **Synapses** | No synapses present within the ganglion | Synapses occur within the ganglion |
| **Fiber Myelination** | Mostly myelinated fibers | Mix of unmyelinated (mostly) and myelinated |

---

### Applied Anatomy

*   **[[Neuroblastoma]]**: A highly malignant pediatric tumor that arises from primitive neural crest cells, specifically developing from the tissue of sympathetic ganglia or the adrenal medulla. The cells are typically small, round, and blue, forming distinctive rosettes.
*   **Stress Response System**: Chronic overstimulation of the sympathetic ganglia can lead to continuous "fight or flight" responses, contributing to conditions such as hypertension, severe anxiety, and palpitation.
*   **[[Horner's syndrome]]**: Results from damage to the sympathetic chain ganglia (particularly the superior cervical ganglion or stellate ganglion), characterized by ptosis, miosis, anhidrosis, and enophthalmos.

---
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
