---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1400
---

### Communication Between Brain Hemispheres

**1. Anatomical Structures Mediating Transfer**
Communication between the two cerebral hemispheres is primarily mediated by two major bundles of commissural nerve fibers:

*   **[[Corpus Callosum]]**: The largest white matter structure in the brain, which provides abundant bidirectional neural connections between most cortical areas of the two cerebral hemispheres. 
*   **[[Anterior Commissure]]**: A much smaller tract that specifically interconnects the anterior portions of the temporal lobes, including the bilaterally paired [[amygdala]].

*Mnemonic:* **C**orpus **C**allosum connects the **C**erebral **C**ortex; **A**nterior **C**ommissure connects the **A**mygdala.

> [!warning] Diagram Alert
> Midsagittal section of the brain highlighting the large sweeping structure of the corpus callosum and the smaller, distinct anterior commissure connecting the two cerebral hemispheres

**2. Functions of Interhemispheric Transfer**
The primary function of these commissural tracts is to make information stored in the cortex of one hemisphere available to the corresponding cortical areas of the opposite hemisphere. This continuous, real-time transfer coordinates thoughts, memories, learning, and motor training to function as a unified whole.

*   **Integration of Motor Control:** Allows the dominant hemisphere (which houses complex language and detailed motor planning) to transmit commands to the nondominant side for bilateral coordinated movements.
*   **Integration of Sensory Information:** Ensures that somatic and visual information received in the nondominant hemisphere is transferred to the dominant hemisphere for cognitive interpretation, naming, and verbal expression.
*   **Emotional Processing:** The anterior commissure ensures that emotional responses and subconscious feelings processed in the amygdala and anterior temporal lobes are shared bilaterally, even if higher cortical communication is severed.

**3. Split-Brain Syndrome (Corpus Callosotomy)**
When the corpus callosum is completely sectioned (a surgical treatment historically used for severe, medically intractable [[epilepsy]]), the two cerebral hemispheres become functionally isolated. This results in a patient having two separate conscious portions of the brain. Clinical evaluation of these patients reveals profound disconnection syndromes:

*   **Language and Motor Disconnection:**
    *   If a verbal command is given (e.g., "raise your left arm"), the patient cannot comply. The spoken word is understood by Wernicke area in the left (dominant) hemisphere, but the command cannot be transferred across to the right motor cortex to execute the left-arm movement.
*   **Visual and Somatosensory Disconnection:**
    *   If an object is placed in the left hand (with eyes closed) or a picture is shown strictly to the left visual field, the information is processed exclusively by the right hemisphere.
    *   Because the sensory information cannot cross the severed corpus callosum to reach the left-sided language centers (Wernicke area and Broca area), the patient **cannot verbally identify or describe** the object.
    *   However, the right hemisphere still "knows" what the object is and can direct the left hand to point to a matching object or physically draw it.
*   **Preserved Emotional Responses:**
    *   Because the anterior commissure is frequently left intact during a corpus callosotomy, emotional information can still pass between hemispheres.
    *   *Example:* If a written command evoking a strong emotional response (e.g., "kiss") is shown only to the right hemisphere, a subconscious emotional response occurs bilaterally. The left hemisphere may not consciously know *why* it feels the emotion but will react to it (e.g., verbally expressing disgust or refusal) based on the emotional transfer from the amygdala.

> [!warning] Diagram Alert
> Illustration of a split-brain patient visual test, showing visual stimuli presented to the left visual field crossing to the right hemisphere, demonstrating the patient's ability to draw the object with the left hand but inability to verbally name it due to disconnection from the left hemisphere's language centers

**4. Complementary Hemispheric Specialization**
Interhemispheric communication is absolutely vital because the cerebral hemispheres exhibit complementary specialization (historically termed "cerebral dominance"). The two sides of the brain process information differently and must share data to create a complete human experience.

| Feature | [[Categorical Hemisphere]] (Usually Left) | [[Representational Hemisphere]] (Usually Right) |
| :--- | :--- | :--- |
| **Primary Roles** | Sequential-analytic processes, logic, reasoning | Visuospatial relations, holistic processing |
| **Language Processing** | Comprehension and generation of spoken and written language (Wernicke area, Broca area) | Understanding inflection, "color" of speech, body language, and getting the point of a joke |
| **Motor/Sensory** | Controls and senses the right side of the body | Controls and senses the left side of the body |
| **Lesion Effects** | [[Aphasia]], profound depression, and intense concern about the disability | Neglect syndrome (ignoring the left side of space or body), lack of concern, or inappropriate euphoria |
| **Specific Cognitive Skills** | Mathematical computation, categorization | Facial recognition, identifying musical themes, spatial manipulation |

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
