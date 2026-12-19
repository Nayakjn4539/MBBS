---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1405
---

# Anterograde Amnesia

### Definition
Anterograde amnesia is a neurological deficit characterized by the complete or almost complete inability to create new declarative memories (long-term memories of verbal, symbolic, or factual information) following an inciting event, disease, or surgical lesion. 

### Anatomical Structures Involved
The condition is primarily caused by bilateral damage to or removal of the:
* [[Hippocampus]]
* [[Amygdala]]
* Medial portions of the temporal lobe cortex

> [!warning] Diagram Alert
> Sagittal view of the human brain highlighting the medial temporal lobe, hippocampus, and amygdala to show the primary structures involved in memory consolidation.

### Pathophysiology of Memory Loss
The fundamental defect in anterograde amnesia is the failure of [[memory consolidation]]—the process by which [[short-term memory]] is converted into stable [[long-term memory]].
* The hippocampus and medial temporal lobes are not the ultimate storage sites for declarative memories, nor are they required for immediate working memory. 
* Instead, these structures are critical for the *processing and transfer* of short-term explicit memories into long-term storage in the neocortex.

### Clinical Presentation and Preserved Functions
Patients with anterograde amnesia exhibit a highly specific pattern of memory deficits and spared cognitive functions:

| Cognitive Function | Status in Anterograde Amnesia | Description/Notes |
| :--- | :--- | :--- |
| **Short-term memory** | Preserved | Patients can retain information for a few seconds to a minute (working memory) as long as they continuously concentrate on it. If distracted even briefly, the information is immediately lost. |
| **Retrograde memory** | Preserved | Patients can successfully recall events, facts, and biographical information that were stored in the brain *prior* to the injury or surgery. |
| **Procedural memory** | Preserved | Also known as [[implicit memory]] or skill memory. Patients can learn new motor tasks, solve new puzzles, and physically improve with practice over time. |
| **Conscious Recollection**| Impaired | Even when a patient successfully learns a new motor skill (showing intact procedural memory), they will have no conscious realization or memory of ever having performed the task before. |

### Classic Case Study: Patient HM
Much of the foundational understanding of anterograde amnesia and the anatomical basis of memory comes from the extensively studied case of Henry Gustav Molaison (Patient HM):
* **History:** At age 27, HM underwent a bilateral medial temporal lobectomy (removal of the amygdala, large portions of the hippocampal formation, and temporal cortex) to treat severe, intractable [[epilepsy]].
* **Outcome:** The surgery successfully controlled his seizures but left him with devastating memory deficits.
* **Clinical Findings:** He retained long-term memories from before the surgery (intact retrograde memory) and possessed normal short-term memory. However, he suffered from profound anterograde amnesia and could not commit new events or facts to long-term memory.
* **Significance:** HM's case proved that the temporal lobes and hippocampus are essential for the *formation* of new declarative memories but are not the final storage sites for these memories.

### Etiology
* Bilateral surgical resection (e.g., for intractable epilepsy).
* [[Traumatic brain injury]] (head trauma), where the duration covered by the amnesia often shortens progressively over time as recovery occurs.
* Ischemic damage or neurodegenerative diseases (such as [[Alzheimer's Disease|Alzheimer disease]]) that destroy CA1 neurons in the ventral hippocampus.

> **Mnemonic:**
> **A**nterograde = **A**fter. You cannot remember anything that happens **A**fter the brain injury. You are essentially trapped in the present moment, unable to form memories **A**head.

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
