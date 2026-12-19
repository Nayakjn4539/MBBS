---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1493
---

# Primary Olfactory Cortex

### Primary Olfactory Cortex (Piriform Cortex)

The primary olfactory cortex is the primary sensory reception area for the sense of smell. The largest and most functionally significant component of this region is the piriform cortex (along with the prepiriform cortex). It is unique among primary sensory cortices because sensory information reaches it *directly* without an obligatory initial relay through the [[thalamus]].

#### Anatomical Location and Inputs
*   **Location:** Situated in the medial temporal lobe, forming a major part of the limbic lobe along with other olfactory-related structures.
*   **Inputs:** Receives direct projections from the [[olfactory bulb]].
    *   Axons of the mitral cells and tufted cells (second-order neurons) form the [[olfactory tract]].
    *   These fibers divide into the [[lateral olfactory stria]] and medial olfactory stria. 
    *   The lateral olfactory stria projects directly to the apical dendrites of pyramidal cells in the piriform cortex.

> [!warning] Diagram Alert
> Neural pathways connecting the olfactory bulb to the piriform cortex, highlighting the lateral olfactory stria and subsequent projections to the orbitofrontal cortex and limbic system

#### Physiological Functions
*   **Conscious Perception of Smell:** The piriform cortex is crucial for the initial conscious recognition and perception of odors.
*   **Odor Discrimination:** Works in conjunction with higher cortical centers to decode the pattern of receptor-cell activity, signaling the specific identity of an odorant.
*   **Response to Sniffing:** The piriform cortex is highly activated during the active mechanical process of sniffing, which draws volatile odorant molecules to the [[olfactory epithelium]].

#### Neural Connections and Projections
The piriform cortex serves as a critical distribution hub, sending olfactory information to two distinct parallel pathways for higher-order processing:

1.  **Pathway for Conscious Discrimination (Neocortical Pathway):**
    *   Projects to the orbitofrontal cortex and frontal cortex.
    *   Transmission occurs either *directly* or via a relay in the mediodorsal nucleus of the thalamus.
    *   **Function:** Fine discrimination of odors and conscious perception.
2.  **Pathway for Emotion and Memory (Limbic Pathway):**
    *   Projects to the [[amygdala]], [[hippocampus]], and entorhinal cortex.
    *   **Function:** Mediates emotional responses to smells (e.g., aversion to putrid smells, pleasure from floral scents) and strongly links odors to deep-seated memories.

#### Regions of the Olfactory Cortex
The piriform cortex is one of five distinct regions comprising the olfactory cortex. 

| Olfactory Cortex Region | Primary Function / Projection |
| :--- | :--- |
| **Piriform Cortex** | Initial conscious perception of odor; projects to orbitofrontal cortex and limbic areas. |
| **Anterior Olfactory Nucleus** | Projects mainly to the contralateral olfactory bulb via the anterior commissure. |
| **Olfactory Tubercle** | Projects to the thalamus and orbitofrontal cortex; involved in reward and motivation. |
| **Amygdala** | Processes emotional, autonomic, and behavioral responses to olfactory stimuli. |
| **Entorhinal Cortex** | Relays olfactory information to the hippocampus; critical for olfactory memories. |

> **Mnemonic for Regions of the Olfactory Cortex:**
> **A**pes **O**ften **P**ick **A**pples **E**agerly
> *   **A** = Anterior Olfactory Nucleus
> *   **O** = Olfactory Tubercle
> *   **P** = Piriform Cortex
> *   **A** = Amygdala
> *   **E** = Entorhinal Cortex

#### Clinical and Applied Physiology
*   **Dysosmia and [[Anosmia]]:** Lesions involving the piriform cortex or its projecting pathways can lead to a distorted sense of smell (dysosmia) or a complete loss of smell (anosmia).
*   **Uncinate Seizures:** Epileptic seizures originating in the medial temporal lobe, involving the uncinate gyrus and nearby piriform cortex, often manifest with an olfactory aura. Patients frequently report a preceding, highly disagreeable hallucinated odor, such as the smell of burning rubber or rotting meat, prior to the onset of the motor seizure.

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
