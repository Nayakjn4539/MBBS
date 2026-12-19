---
status: pending
tags: []
subject: Physiology
topic: Motor System
up: 1227
---

# Speech Physiology

### Physiology of Language and Speech

The ability to communicate through spoken and written language is a highly evolved function of the human [[central nervous system]]. The physiology of speech involves the integration of sensory perception, cognitive formulation of thoughts, and precise motor execution. 

#### Components of Speech
Speech relies on two principal mechanical stages of mentation and motor control:
1. **Formation of thoughts and choice of words:** This occurs in the sensory association areas of the cerebral cortex, primarily guided by Wernicke's area.
2. **Motor control of vocalization:** The actual physical act of speech, which is subdivided into two mechanical functions:
   * **Phonation:** Achieved by the [[larynx]] (specifically the vocal cords), which acts as a vibrator.
   * **Articulation:** Achieved by the muscular movements of the mouth, lips, tongue, and pharynx. This process is controlled by the facial and laryngeal regions of the motor cortex, with the [[cerebellum]] and [[basal ganglia]] controlling the rapid sequences, timing, and intensities of muscle contractions.

#### Major Cortical Language Areas
The areas of the brain responsible for processing language and speech are collectively known as the language zone. These are typically located in the [[categorical hemisphere]] (usually the left hemisphere).
* **Wernicke's area (Sensory Speech Area):** Located in the posterior part of the superior temporal gyrus. It is the primary center for language comprehension (both spoken and written). 
* **Broca's area (Motor Speech Area):** Located anterior to the [[primary motor cortex]] and immediately above the sylvian fissure in the frontal lobe. It is responsible for processing information into a coordinated, detailed motor pattern for vocalization and word formation.
* **Angular gyrus:** Located posterior to Wernicke's area. It processes visually perceived words and symbols, feeding this information into Wernicke's area to extract meaning from reading.
* **[[Arcuate fasciculus]]:** A critical bundle of neural fibers that acts as the communication bridge, transmitting signals from Wernicke's area to Broca's area.

> [!warning] Diagram Alert
> lateral view of the cerebral hemisphere mapping the locations of Wernicke's area, Broca's area, the angular gyrus, and the primary motor cortex

#### Mechanism of Speech Production
The process of perceiving a stimulus (e.g., reading a text or identifying a visual object) and subsequently speaking involves a highly coordinated neural pathway:
1. Visual information is received and processed in the [[primary visual cortex]] and higher-order visual areas.
2. The visual signal is relayed to the angular gyrus, which interprets the visual words or symbols.
3. Information passes to **Wernicke's area**, where the thoughts are formulated and the meaning of the words is comprehended.
4. The formulated thoughts are transmitted via the **arcuate fasciculus** to **Broca's area**.
5. Broca's area translates the message into a highly detailed and coordinated motor program for speech.
6. This motor pattern is projected via a speech articulation area in the insula to the facial and laryngeal regions of the **primary motor cortex**.
7. The motor cortex sends descending signals to coordinate the muscles of the lips, tongue, and larynx to produce articulated speech.

> [!warning] Diagram Alert
> flowchart showing the sequential pathway of nerve impulses from visual/auditory perception to the motor execution of speech

#### Cerebral Dominance and Asymmetry
Language functions are highly lateralized in the human brain, leading to the concept of complementary specialization of the cerebral hemispheres:
* **Categorical hemisphere:** Typically the left hemisphere (in nearly all right-handed and most left-handed individuals). It is specialized for sequential-analytic processes, language, categorization, and symbolization.
* **[[Representational hemisphere]]:** Typically the right hemisphere. It is specialized for visuospatial relations, recognizing musical themes, identifying objects by form, and facial recognition.

#### Pathophysiology: Disorders of Language and Speech
Disorders can arise from lesions at various points along the cortical and motor pathways.

**1. [[Aphasia]]**
Aphasias are abnormalities of language function (understanding or expressing) caused by lesions in the language centers of the categorical hemisphere.

| Type of Aphasia | Location of Lesion | Characteristics |
| :--- | :--- | :--- |
| **Motor (Nonfluent) Aphasia** | Broca's area | Patient understands spoken/written language perfectly but is unable to formulate words. Speech is effortful, uncoordinated, and lacks grammatical structure. |
| **Sensory (Fluent) Aphasia** | Wernicke's area | Patient cannot comprehend spoken or written language. Speech is fluid and articulate but completely meaningless ("word salad"). |
| **Conduction Aphasia** | Arcuate fasciculus | Comprehension is intact, and speech is fluent. However, the patient cannot repeat words spoken to them due to the disconnect between sensory and motor speech areas. |
| **Anomic Aphasia** | Angular gyrus | Patient understands language and speaks fluently but has severe difficulty recalling specific names of objects (anomia). |
| **Global Aphasia** | Widespread damage (Broca's + Wernicke's) | Severe impairment of both language comprehension and speech production. |

> **Mnemonic for Aphasias:**
> * **B**roca's aphasia = **B**roken speech (Motor defect).
> * **W**ernicke's aphasia = **W**ord salad / "**W**hat did you say?" (Comprehension defect).

**2. Aphonia**
An impairment or total loss of phonation. This typically occurs due to paralysis of the vocal cords (e.g., from damage to the vagus nerve) or paralysis of the respiratory muscles, which prevents sufficient air from passing through the larynx for sound production.

**3. Dysarthria**
A disorder of articulation. The patient has fully intact language comprehension and thought formulation, but speech is slurred and poorly articulated. This is usually caused by neuromuscular defects, such as lesions in the cerebellum, basal ganglia, or the lower motor neurons controlling the tongue, lips, and palate.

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
