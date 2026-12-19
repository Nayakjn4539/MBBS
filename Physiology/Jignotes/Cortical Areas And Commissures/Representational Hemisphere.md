---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1380
---

# Representational Hemisphere

The concept of cerebral dominance has historically designated the hemisphere controlling language as the "dominant" one, leaving the other to be termed "nondominant". However, this terminology has been largely replaced by the concept of **complementary specialization**. In this framework, the hemispheres are divided functionally into the [[categorical hemisphere]] (usually the left, handling sequential-analytic processes and language) and the **representational hemisphere** (usually the right, handling visuospatial and holistic processing).

#### Core Functions of the Representational Hemisphere
The representational hemisphere is highly specialized for understanding and processing **spatiotemporal relations** and holistic environmental integration. 

*   **Visuospatial Relations**: Responsible for the comprehension of spatial contexts and three-dimensional spaces.
*   **Object Identification by Form**: Capable of identifying physical objects simply by their form and shape via touch (associated with stereognosis).
*   **Facial Recognition**: Specialized in recognizing and remembering faces and associated expressions.
*   **Musical Ability**: Processes and recognizes musical themes, melodies, and non-verbal auditory stimuli.
*   **Body Image Recognition**: Integrates sensory data to maintain an awareness of the body's spatial orientation and image.
*   **Sensory & Motor Processing**: 
    *   Processes the contralateral (**left**) visual field.
    *   Processes somatic sensations and fine motor control for the contralateral (**left**) side of the body.
    *   Exhibits a hearing preference for the **left ear**.
    *   Receives **right-side** olfaction (due to uncrossed olfactory pathways).

> [!warning] Diagram Alert
> A schematic illustration of the brain showing the left and right hemispheres split by the corpus callosum, highlighting the functional specializations of each hemisphere (e.g., language on the left, visuospatial and music on the right).

#### Mnemonic for Representational Hemisphere Functions
To remember the key functions of the **R**ight (Representational) Hemisphere, think of the acronym **SMART**:
*   **S**patial and spatiotemporal relations
*   **M**usical ability
*   **A**rtistic and holistic processing
*   **R**ecognition of faces and body image
*   **T**actile identification of objects by form

#### Clinical Significance and Lesions
Damage to the representational hemisphere (specifically involving the parietal lobe or parietal association cortex) leads to distinct clinical syndromes that do not typically involve language deficits, but rather profound perceptual and spatial anomalies.

1.  **Neglect Syndrome (Contralateral Neglect)**:
    *   Localized lesions in the right parietal lobe often result in a profound lack of awareness of the contralateral (left) side of the environment and the patient's own body.
    *   **Personal Neglect Syndrome**: The patient may avoid using the left arm or hand, forget to wash or groom the left side of the body, and act as if that half of the body does not exist.
    *   When asked to copy a drawing (e.g., a clock), the patient may completely omit the left half of the image.
2.  **Astereognosis**:
    *   Inability to recognize objects placed in the contralateral hand simply by feeling their shape and texture, despite intact primary tactile sensation.
3.  **Loss of Prosody and Musicality**:
    *   Difficulty appreciating or expressing the emotional tone, rhythm, and melody of speech (aprosodia) or music.

#### Comparison: Representational vs. Categorical Hemisphere

| Feature | Categorical Hemisphere | Representational Hemisphere |
| :--- | :--- | :--- |
| **Typical Location** | Left hemisphere (in >90% of right-handed individuals) | Right hemisphere |
| **Primary Processing Style** | Sequential-analytic processes | Visuospatial and holistic processes |
| **Language & Speech** | Dominant (contains Broca's area and Wernicke's area) | Non-dominant (though handles emotional tone/prosody) |
| **Cognitive Strengths** | Categorization, symbolization, mathematics, logic | Form recognition, facial recognition, musical themes |
| **Major Deficit on Lesion** | [[Aphasia]] (fluent or non-fluent), language comprehension deficits | Neglect syndrome, astereognosis, spatial disorientation |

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
