---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1384
---


*Please note: The detailed information provided below regarding the mechanisms, classifications, and clinical features of apraxia is not from my sources and you may want to independently verify that information.*

# Apraxia (CNS): Cortical Areas and Commissures

### Definition and Overview
*   Apraxia is a higher-order neurological motor disorder characterized by the inability to execute learned, purposeful movements on command.
*   This deficit occurs *despite* the patient having the desire to perform the task and possessing intact motor strength, sensory function, and cerebellar coordination.
*   It represents a disconnect between the *idea* of a movement and the motor execution of that movement. 

### Pathophysiology and Associated Cortical Areas
Apraxia generally arises from lesions affecting the cerebral cortex and its interconnections (commissures), particularly those networks responsible for motor planning and sequencing. 

| Cortical Area / Commissure | Role in Motor Planning | Effect of Lesion (Apraxia) |
| :--- | :--- | :--- |
| **Dominant Parietal Lobe** (usually left) | Integration of visual, somatosensory, and spatial information to form the "concept" of an action. | Causes bilateral ideomotor apraxia or ideational apraxia. |
| **Premotor Cortex** (Brodmann Area 6) | Translates the motor concept into a specific motor program. | Causes motor apraxia or profound difficulty with complex sequencing. |
| **[[Supplementary Motor Area]]** (SMA) | Involved in the internal generation and planning of sequential motor actions. | Impairs complex, bimanual coordinated movements. |
| **[[Corpus Callosum]]** (Commissural fibers) | Transfers motor planning information from the dominant hemisphere to the non-dominant motor cortex. | Causes callosal apraxia (or sympathetic apraxia), resulting in apraxia of the non-dominant (usually left) limb. |

### Classification of Apraxia

#### 1. Ideomotor Apraxia
*   **Definition:** The most common form of the disorder. The patient knows *what* to do (the concept is intact) but has lost the motor plan of *how* to do it.
*   **Presentation:** Inability to perform a motor act on verbal command or to imitate an action (e.g., asking the patient to "pretend to brush your teeth" or "salute"). The patient may frustratingly use a body part as the object itself (e.g., using their index finger as the actual toothbrush).
*   **Localization:** Left parietal lobe or premotor cortex.

#### 2. Ideational Apraxia
*   **Definition:** The patient loses the overall concept or sequence of a complex motor task.
*   **Presentation:** Inability to formulate the sequence required for a multi-step task involving tools. For example, when asked to mail a letter, the patient might fold the envelope and try to insert it into the paper. 
*   **Localization:** Extensive bilateral parietal lobe lesions or diffuse neurodegeneration (e.g., [[Alzheimer's disease]]).

#### 3. Constructional Apraxia
*   **Definition:** Inability to draw, copy geometric designs, or assemble objects.
*   **Presentation:** The patient fails clock-drawing tests or cannot copy intersecting pentagons.
*   **Localization:** Often associated with lesions in the non-dominant parietal lobe (usually the right hemisphere).

#### 4. Gait Apraxia
*   **Definition:** The loss of the ability to use the lower limbs properly for walking.
*   **Presentation:** Characterized by a "magnetic," shuffling gait where the feet appear glued to the floor.
*   **Localization:** Often associated with frontal lobe lesions or normal pressure hydrocephalus.

#### 5. Oculomotor Apraxia
*   **Definition:** Difficulty in directing voluntary eye movements to visual targets.
*   **Presentation:** The patient must turn their entire head to track an object because they cannot initiate voluntary [[saccades]].

#### 6. Apraxia of Speech (Verbal Apraxia)
*   **Definition:** A speech disorder where the brain has trouble coordinating the muscle movements necessary to say words.
*   **Presentation:** Inconsistent speech errors, groping for sounds, and disrupted prosody. Often co-occurs with Broca's aphasia.
*   **Localization:** Left inferior frontal gyrus and anterior insula.

### Clinical Diagnosis and Assessment
A thorough [[Cervical Spine Injuries#Neurological Examination|neurological examination]] is required to rule out primary motor or sensory deficits before diagnosing apraxia.
*   **Command Testing:** Ask the patient to perform pantomime actions (e.g., "Show me how you use a hammer").
*   **Imitation Testing:** If they fail verbal commands, ask them to copy your specific movements.
*   **Tool Use:** Provide the actual object. In many cases of ideomotor apraxia, providing the actual tool drastically improves performance compared to pantomiming the action.
*   **Rule Out Alternatives:** Ensure the patient does not have [[aphasia]] (failure to understand the command), paresis (muscle weakness), or sensory ataxia (loss of proprioception).

> [!warning] Diagram Alert
> flowchart showing the neuroanatomical pathway of motor planning from the dominant parietal lobe through the arcuate fasciculus to the premotor cortex, and across the corpus callosum to the contralateral motor cortex, indicating where lesions cause specific types of apraxia

### Mnemonic
To remember the key criteria for diagnosing Apraxia, use **APRAXIA**:
*   **A**bsent
*   **P**urposeful
*   **R**esponse
*   **A**lthough
*   e**X**ecution
*   **I**s
*   **A**vailable (meaning motor pathways and sensory pathways are completely intact and capable of movement).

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
