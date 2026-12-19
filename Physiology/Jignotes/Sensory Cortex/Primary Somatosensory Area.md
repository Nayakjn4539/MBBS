---
status: pending
tags: []
subject: Physiology
topic: Sensory Cortex
up: 1200
---

# Primary Somatosensory Area

### Functional Anatomy and Location
The Primary Somatosensory Area (also referred to as Somatosensory Area I or SI) is the primary cortical region responsible for receiving and processing somatic sensory information from the body.

*   **Location**: It resides in the parietal lobe, specifically situated on the posterior bank and floor of the central sulcus along the postcentral gyrus.
*   **Brodmann's Areas**: It encompasses Brodmann's area 3, 1, and 2. Area 3 is further subdivided into area 3a and area 3b.

*Mnemonic to remember the order of areas in SI:* **3** is deep in the sulcus, **1** is on the crown, and **2** is posterior. Always say it as **3, 1, 2** to reflect the anatomical progression from anterior to posterior!

### Inputs and Outputs
The SI cortex functions as a major integration hub, heavily interconnected with sensory relay centers and motor execution areas.

*   **Afferent Inputs (Receiving)**:
    *   Ventral Posterolateral (VPL) nucleus of the [[thalamus]] (main relay for sensory inputs from the body).
    *   Somatosensory Area II (SII).
    *   Brainstem nuclei (receives monoaminergic inputs from the locus ceruleus and raphe nuclei).
*   **Efferent Outputs (Projecting)**:
    *   VPL nucleus of the thalamus (for feedback regulation).
    *   Somatosensory Area II (SII).
    *   [[Somatosensory association cortex]] (Brodmann's area 5 and Brodmann's area 7).
    *   Motor cortex (Brodmann's area 4 and Brodmann's area 6) to facilitate sensory-motor coordination.

### Sub-Regions Based on Modality Specificity
The distinct sub-regions of SI are specialized to respond to different forms of sensory stimuli (modality specificity), distinguishing between superficial cutaneous touch and deep tissue signals.

| Cortical Area | Primary Stimulus Response | Notes |
| :--- | :--- | :--- |
| **Area 3b** | Cutaneous stimulation | Main receiving area for tactile information from the skin. |
| **Area 1** | Cutaneous and deep stimulation | Processes mixed modality information. |
| **Area 3a and 2** | Deep stimulation | Primarily receives input from muscle spindles and joint receptors; responds poorly to cutaneous stimuli. |

### Topographic Organization: The Sensory Homunculus
The entire contralateral side of the body is spatially mapped onto the Primary Somatosensory Area. This topographic representation is called the [[sensory homunculus]]. Interestingly, the body is represented twice within SI: once fully in area 3b and again in area 1.

> [!warning] Diagram Alert
> A drawing of the sensory homunculus overlaid on a coronal section of the postcentral gyrus, showing the disproportionate sizes of the face, lips, and hands compared to the trunk and legs.

*   **Spatial Orientation**:
    *   **Lateral Surface**: Represents the face, lips, and head.
    *   **Dorsolateral Surface**: Represents the hand, fingers, and upper extremity.
    *   **Medial Surface (Longitudinal Fissure)**: Represents the lower extremity, foot, and genitals.
*   **Proportional Representation**: The size of the cortical receiving area devoted to a specific body part is *directly proportional to the density of specialized sensory receptors* in that area, rather than the physical size of the body part itself.
    *   **Largest Cortical Areas**: Dedicated to the lips (critical for vocalization/feeding) and the thumb/fingers (critical for fine, skilled tactile manipulation).
    *   **Smallest Cortical Areas**: Dedicated to the trunk and back, which have sparse sensory innervation.

### Columnar Organization
Neurons within the somatosensory cortex are arranged in highly structured vertical columns that run perpendicular to the cortical surface. 
*   Each column acts as an independent computational unit dedicated to a highly specific receptive field and a single sensory modality.
*   *Example*: A cortical column located in area 3b will respond strictly to cutaneous stimulation from rapidly adapting mechanoreceptors, while a directly adjacent column in area 3a will respond only to deep joint movement detected by slowly adapting mechanoreceptors.

### Feature Extraction
SI does not just passively receive tactile data; it initiates higher-order processing known as **feature extraction**.
*   Within Brodmann's area 1, specific groups of neurons respond preferentially to the *direction* of a stimulus. For instance, a neuron may fire rapidly when an object brushes across the skin from left to right, but remain completely silent if the object moves from right to left.

### Clinical Significance: Lesions of SI
Because SI is critical for processing the discriminatory aspects of sensation, lesions in this cortical area (such as from an [[Focal Cerebral Ischemia|ischemic stroke]] involving the middle cerebral artery) result in profound sensory deficits on the contralateral side of the body.
*   **Loss of Fine Touch**: Inability to accurately localize a tactile stimulus on the body surface.
*   **Astereognosis (Tactile Agnosia)**: The inability to identify common objects (like a key or a coin) placed in the hand by touch alone, despite having intact basic pressure sensation.
*   **Agraphesthesia**: The inability to recognize letters or numbers traced lightly on the skin.
*   **Loss of Conscious Proprioception**: Decreased awareness of joint positioning and movements.
*   *Note*: Crude pain and temperature perception are usually preserved because these modalities are heavily processed at the level of the thalamus and brainstem.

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
