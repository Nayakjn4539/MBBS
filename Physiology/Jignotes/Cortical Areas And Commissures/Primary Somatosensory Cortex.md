---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1373
---


# Primary Somatosensory Cortex (SI)

The primary somatosensory cortex (SI) is the principal cerebral area associated with the initial processing of somatic sensory information. It receives highly organized sensory inputs from the body and is critical for the perception and localization of somatic sensations.

### Anatomical Location
*   **Location:** Situated in the postcentral gyrus of the parietal lobe, located immediately posterior to the central sulcus (central fissure).
*   **Brodmann's Designation:** It encompasses Brodmann's areas 3, 1, and 2. Area 3 is further subdivided into area 3a and area 3b.

> **Mnemonic:** 
> To remember the Brodmann areas for the primary somatosensory cortex, think: **"1, 2, 3, Touch Me!"** (Areas 3, 1, 2 are responsible for processing touch and somatic sensations).

> [!warning] Diagram Alert
> structural map of the human cerebral cortex showing Brodmann's areas 3, 1, and 2 located sequentially in the postcentral gyrus behind the central sulcus

### Sub-regions and Modality Specificity
The SI is divided into distinct sub-regions based on their modality specificity (whether they respond to cutaneous stimuli from the skin or deep stimuli from muscles and joints).

| Brodmann's Area | Primary Sensory Modality Processed | Source of Stimulation |
| :--- | :--- | :--- |
| **Area 3b** | Mainly Cutaneous | Rapidly adapting mechanoreceptors from the skin |
| **Area 1** | Both Cutaneous and Deep | Mixed input from skin, muscles, and joints |
| **Area 3a** | Mainly Deep | Slowly adapting mechanoreceptors from muscles and joints |
| **Area 2** | Mainly Deep | Proprioceptive inputs from muscles and joints |

### Topographic Organization: The Sensory Homunculus
The representation of the body within the somatosensory cortex is highly organized into a spatial map known as the [[sensory homunculus]] (meaning "little man"). The entire body is represented twice in SI (once in area 3b and again in area 1).

*   **Spatial Orientation:** The lower extremities and feet are represented on the medial surface of the cerebral hemisphere (dipping into the longitudinal fissure). Moving superiorly and laterally across the convexity of the hemisphere, the representations map the trunk, arms, hands, face, and finally the intra-abdominal structures near the lateral fissure (Sylvian fissure).
*   **Disproportionate Representation:** The size of the cortical receiving area is *directly proportional* to the number of specialized sensory receptors in that peripheral area, not the physical size of the body part. 
*   **Highly Represented Areas:** The lips, face, thumb, and fingers occupy massive areas of the somatosensory cortex due to their involvement in highly skilled, discriminative tactile tasks.
*   **Poorly Represented Areas:** The trunk and back have relatively small representations due to a lower density of sensory receptors.

> [!warning] Diagram Alert
> coronal section of the postcentral gyrus illustrating the sensory homunculus, showing the disproportionately large lips, face, and hands mapping laterally, and the smaller trunk and legs mapping medially

### Columnar Organization
Neurons within the primary somatosensory cortex are arranged in vertical functional columns, each a fraction of a millimeter in diameter, containing thousands of neurons.
*   These columns extend perpendicularly from the cortical surface down through all six layers of the neocortex.
*   Adjacent cortical columns process different sensory modalities. For instance, one column in area 3b responds exclusively to cutaneous stimulation, while a neighboring column in area 3a responds to deep joint or muscle stretch. 
*   This columnar arrangement allows the cortex to simultaneously analyze multiple aspects of a sensory stimulus (e.g., pressure, direction, and texture) independently.

### Afferent and Efferent Connections
The SI functions as a massive integration hub, receiving and sending signals through specific neural pathways.

**Inputs (Afferents):**
*   **[[Ventral posterolateral nucleus]] (VPL):** Relays sensory information (touch, vibration, proprioception) from the body via the dorsal column-medial lemniscus pathway.
*   **[[Ventral posteromedial nucleus]] (VPM):** Relays sensory information from the face and head via the trigeminal pathway.
*   **[[Secondary somatosensory area]] (SII):** Provides inter-cortical sensory feedback.
*   **Brainstem Nuclei:** Monoaminergic inputs from the locus ceruleus and raphe nucleus modulate arousal and thalamocortical transmission.

**Outputs (Efferents):**
*   **[[Thalamus]] (VPL/VPM):** SI projects back to these nuclei to modulate and filter incoming sensory signals.
*   **[[Somatosensory association cortex]] (Areas 5 and 7):** Sends processed data to the posterior parietal lobe to decipher deeper meanings of the sensory information (e.g., recognizing an object's shape).
*   **Motor cortex (Areas 4 and 6):** Directly communicates with motor areas to facilitate sensory-motor coordination and guide precise voluntary movements.

### Applied Physiology and Lesions
Damage to the primary somatosensory cortex leads to profound deficits in discriminative sensory functions on the contralateral (opposite) side of the body. 

*   **Loss of Fine Discrimination:** The patient loses the ability to judge fine degrees of pressure, weight, or texture.
*   **Astereognosis:** The inability to identify an object (e.g., a key or a coin) solely by touch, despite intact basic touch sensation.
*   **Agraphesthesia:** The inability to recognize numbers or letters drawn on the skin.
*   **Loss of Proprioception:** Inability to consciously perceive the position of limbs in space, leading to uncoordinated movements.
*   *Note on Pain and Temperature:* Lesions in SI do *not* completely abolish the perception of pain and temperature, because these modalities are consciously perceived to a significant degree at the level of the thalamus and reticular formation. However, the cortex is required to *precisely localize* the source of the pain and assess its exact quality.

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
