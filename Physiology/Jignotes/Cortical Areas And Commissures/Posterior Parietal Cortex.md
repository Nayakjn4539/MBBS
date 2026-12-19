---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1378
---

# Posterior Parietal Cortex

### Functional Anatomy and Location
The posterior parietal cortex is a critical region of the cerebral cortex located within the parietal lobe, positioned immediately posterior to the [[primary somatosensory cortex]] (SI and SII). It functions predominantly as the [[somatosensory association cortex]] and plays a major role in integrating multisensory information. 

*   **Brodmann's Areas**: It primarily consists of Brodmann's area 5 and Brodmann's area 7.
*   **Larger Complex**: It forms the superior portion of the expansive parieto-occipitotemporal association area, which is bounded by the somatosensory, visual, and auditory cortices.

> [!warning] Diagram Alert
> A lateral view of the cerebral hemisphere highlighting the posterior parietal cortex, explicitly labeling Brodmann's areas 5 and 7, and demonstrating their relation to the central sulcus and primary somatosensory cortex.

### Connections of the Posterior Parietal Cortex
The posterior parietal cortex acts as a high-level integration center, translating sensory input into context for motor planning and spatial awareness.

#### Afferent Inputs
*   Receives extensive projections from the primary somatosensory cortex (Areas 3, 1, and 2).
*   Receives integrated sensory input from the visual cortex and [[Cochlea|auditory cortex]] to form a cohesive map of the body and external extrapersonal space.

#### Efferent Outputs
*   **Area 5**: Projects heavily to the premotor cortex and [[primary motor cortex]] to assist in the planning and generation of complex somatic movements.
*   **Area 7**: Projects to the parahippocampal gyrus and other subcortical areas destined for limbic structures, bridging spatial awareness with memory and emotion.

### Physiological Functions
1.  **Sensory Integration**: Processes and integrates somatosensory, visual, and auditory information.
2.  **Spatial Context & Body Image**: It constructs a conscious representation of the body's position in space (body schema) and maps the immediate extrapersonal space.
3.  **Motor Execution**: Provides the necessary spatial and sensory context to the frontal lobe for executing goal-directed voluntary motor activities.

### Clinical Pathology and Lesions
Because the cerebral hemispheres possess complementary specialization, lesions in the posterior parietal cortex present differently depending on whether the dominant or non-dominant hemisphere is affected.

#### Lesions of the Non-Dominant Hemisphere (Usually Right)
Damage to the right parietal association cortex produces profound deficits in spatial awareness, most notably **cortical neglect** (or neglect syndrome).
*   **Contralateral Neglect**: The patient completely ignores objects, events, and individuals in the left visual field. 
*   **Drawing/Constructional Deficits**: When asked to copy a picture (like a clock or a house), the patient typically draws only the right half, completely omitting the left side.
*   **Anosognosia**: The patient denies the existence of their left arm and leg, fails to dress the left side of their body, and denies having any neurological deficit.

#### Lesions of the Dominant Hemisphere (Usually Left)
Damage to the left parietal association cortex generally spares global spatial awareness but disrupts highly specific, higher-order processing of somatosensory symbols and mathematics.
*   **Astereognosis**: The inability to identify an object (e.g., a key or a coin) purely by touch, despite having intact primary touch sensation.
*   **Agraphesthesia**: The inability to identify letters or numbers "drawn" on the palm of the hand.
*   **Gerstmann's syndrome**: Includes a cluster of specific deficits: finger agnosia (inability to name/identify fingers), acalculia (inability to perform mathematical calculations), right-left disorientation, and agraphia.

### High-Yield Summary Table: Parietal Cortex Lesions

| Hemisphere | Classic Clinical Syndrome | Key Clinical Findings |
| :--- | :--- | :--- |
| **Non-Dominant (Right)** | Neglect syndrome | Ignores left side of space/body, anosognosia, incomplete drawings (missing left side). |
| **Dominant (Left)** | Higher-order sensory loss | Astereognosis, agraphesthesia, Gerstmann's syndrome (acalculia, finger agnosia). |

> **Mnemonic for Parietal Lobe Lesions:**
> *   **R**ight Parietal Lesion = **R**oom/Space is missing (Spatial Neglect).
> *   **L**eft Parietal Lesion = **L**etters & **L**ogic are missing (Agraphesthesia, Acalculia).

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
