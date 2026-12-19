---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1397
---

# Working Memory

### Definition and Overview

Working memory is a highly specialized form of temporary memory storage that keeps information readily available and active in the mind for a very short duration (seconds to minutes). It allows an individual to hold and manipulate information required for complex cognitive tasks, such as intellectual reasoning, comprehension, and planning, before the information is either discarded or consolidated into [[long-term memory]]. 

### Neuroanatomical Basis

The various forms of memory are anatomically segregated within the [[central nervous system]]. 

*   **[[Prefrontal cortex]]**: This is the primary anatomical substrate for working memory. It actively holds and processes incoming data.
*   **[[Hippocampus]] and Medial temporal cortex**: Working memory areas in the prefrontal cortex are extensively connected to the hippocampus and adjacent parahippocampal gyri. These temporal lobe structures are essential for converting temporary working memory into stable long-term memory (a process known as [[memory consolidation]]).
*   **Neocortex**: Serves as the ultimate storage site for consolidated remote memories.

| Memory Type | Primary Neuroanatomical Location | Function/Characteristics |
| :--- | :--- | :--- |
| **Working memory** | Prefrontal cortex | Actively holding and manipulating information for immediate use. |
| **[[Short-term memory]]** | Hippocampus / Medial temporal lobe | Temporary retention of events; required for consolidation into long-term storage. |
| **Long-term memory** | Various parts of the Neocortex | Stable, permanent storage of facts and events. |

> [!warning] Diagram Alert
> flowchart showing the transition of information from working memory in the prefrontal cortex to the hippocampus for memory consolidation, and finally to the neocortex for long-term storage

### Physiological Characteristics

*   **Attention-Dependent Maintenance:** As long as an individual concentrates or focuses on the task at hand, the information remains in the working memory. 
*   **Vulnerability to Distraction:** If the individual is distracted even briefly, the neural activity sustaining the memory is interrupted, and the information regarding what they were doing or proposed to do is instantly lost.
*   **Biochemical Mechanism:** Unlike long-term memory, which requires the activation of genes and the synthesis of new proteins to alter synaptic strength permanently, working memory relies on temporary electrical or chemical changes at the synapse (e.g., continuous reverberating neural circuits or transient accumulation of calcium ions in the presynaptic terminal).

### Clinical Correlates

#### Bilateral Hippocampal Destruction and Patient HM
Patients who suffer from bilateral destruction of the ventral hippocampus lose the ability to form new long-term memories (a condition known as [[anterograde amnesia]]). However, these patients still possess an **intact working memory** and intact remote memories. 
*   *Clinical Presentation:* They can perform tasks and converse normally as long as they maintain strict concentration. Once their attention shifts, the information in their working memory decays rapidly, and they have no recollection of the event.

#### [[Alzheimer's Disease|Alzheimer Disease]]
The cytopathologic hallmarks of Alzheimer disease include the accumulation of amyloid plaques and neurofibrillary tangles, which prominently destroy CA1 neurons within the hippocampus. 
*   *Clinical Presentation:* In the early and moderate stages, patients experience striking defects in converting new experiences into stable memories. Similar to patients with focal hippocampal lesions, their working memory processes and implicit reflexes remain generally intact initially, but they cannot retain newly acquired declarative information once distracted.

### Mnemonic for Memory Locations
To remember the primary locations for different memory types, use the phrase: **W**orking **P**rofessionals **S**hoot **H**igh, **L**anding **N**ew-heights!
*   **W**orking memory -> **P**refrontal cortex
*   **S**hort-term memory -> **H**ippocampus
*   **L**ong-term memory -> **N**eocortex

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
