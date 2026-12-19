---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1394
---

# Implicit Memory

### Implicit Memory (Nondeclarative Memory)

Implicit memory is a major subdivision of long-term memory that does not involve conscious awareness or intentional recall. It is primarily responsible for the retention of reflexive motor skills, perceptual skills, and learned habits. 

#### Core Characteristics
*   **Unconscious Recall:** Functions completely without conscious awareness; the individual performs the learned task automatically.
*   **Hippocampus-Independent:** Unlike explicit (declarative) memory, the retention and storage of implicit memory do not require the integrity of the [[hippocampus]] or the medial temporal lobe.
*   **Acquisition:** Acquired through repetitive practice and conditioning. 
*   **Transition from Explicit to Implicit:** Complex motor activities (such as riding a bicycle) initially require conscious effort ([[explicit memory]]) but transition into implicit memory once the task is thoroughly learned and practiced.

> [!warning] Diagram Alert
> flowchart showing the classification of implicit memory into its four major subtypes and their corresponding anatomical brain regions

#### Subtypes of Implicit Memory
Implicit memory is broadly subdivided into four distinct categories, each relying on different neuroanatomical structures for processing and storage.

| Subtype of Implicit Memory | Description | Primary Neuroanatomical Substrate |
| :--- | :--- | :--- |
| **Procedural memory (Skills and Habits)** | The memory of learned motor skills, habits, and automated behaviors (e.g., typing, playing a piano, riding a bike). | Striatum, [[Cerebellum]], Motor cortex |
| **Priming and Perceptual Learning** | The facilitation of the recognition of words, objects, or concepts by prior exposure to them. | Neocortex |
| **Associative learning** | Learning a relationship between two stimuli. Includes **classical conditioning** and **operant conditioning**. | **Emotional responses:** [[Amygdala]] <br>**Skeletal musculature:** Cerebellum |
| **Nonassociative learning** | Learning that occurs without associating two different stimuli. Includes **[[habituation]]** (decreased response to a repeated, insignificant stimulus) and **[[sensitization]]** (increased response after a noxious stimulus). | Reflex pathways |

#### Mechanism of Memory Consolidation
The fundamental basis for creating implicit memory (and memory in general) is **synaptic plasticity**. 
*   Repetitive transmission of impulses along specific neural circuits induces permanent structural and biochemical changes in the synapses.
*   Forms of implicit memory depend heavily on cellular processes like **[[long-term potentiation]] (LTP)** and **[[long-term depression]] (LTD)** within the cerebellum, striatum, and respective reflex arcs.

#### 🧠 Mnemonic for Subtypes of Implicit Memory
To easily remember the four types of implicit memory, use the acronym **PANS**:
*   **P**rocedural (skills & habits)
*   **A**ssociative (classical conditioning)
*   **N**onassociative (habituation/sensitization)
*   **S**ubconscious Priming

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
