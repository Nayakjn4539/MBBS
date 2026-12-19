---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1393
---

# Explicit Memory

Explicit memory, also known as declarative memory, is a fundamental form of memory that is strictly associated with consciousness and conscious awareness. It encompasses the storage and retrieval of factual knowledge about people, places, things, and specific events. 

> [!warning] Diagram Alert
> Flowchart classifying the forms of memory, branching into explicit (declarative) and implicit (nondeclarative), and further sub-classifying explicit memory into episodic and semantic types with their respective brain regions.

#### Subtypes of Explicit Memory
Explicit memory is broadly divided into two major subtypes based on the nature of the information being stored and retrieved:

| Subtype | Characteristics | Examples |
| :--- | :--- | :--- |
| **Episodic memory** | Involves the memory of specific events and experiences. It includes context such as the surroundings, time relationships, causes, and the meaning of the experience. | Remembering a specific childhood birthday party or what you ate for breakfast today. |
| **Semantic memory** | Involves the memory of abstract facts, words, rules, and language. | Knowing that Paris is the capital of France or understanding the rules of mathematics. |

*Note: While initially required for learning tasks (like riding a bicycle), explicit memories can become implicit once the task is thoroughly learned and automatic.*

#### Anatomical Basis and Integration
The processing, retention, and storage of explicit memory involve a highly coordinated network of structures, primarily localized to the medial temporal lobe. 

*   **[[Hippocampus]] and medial temporal lobes:** These structures are essential for the retention of explicit memories and the conversion of short-term memory to long-term memory. The hippocampus acts as a processing center rather than the final storage site for declarative memories.
*   **[[Prefrontal cortex]]:** Primarily responsible for working memory (the temporary storage and manipulation of information).
*   **Neocortex:** Serves as the ultimate storage site for long-term explicit memories. 
*   **Output Pathways:** Information from working memory areas connects to the hippocampus and parahippocampal regions. Output then leaves the hippocampus via the subiculum and the entorhinal cortex to bind and strengthen neural circuits across different neocortical areas, ultimately forming stable remote memories.

> **Mnemonic:** To remember the two types of explicit memory, think **"SEE Explicitly"**:
> **S**emantic
> **E**pisodic
> **E**xplicit

#### Clinical Correlates and Pathophysiology

**[[Anterograde Amnesia]]**
Bilateral destruction of the ventral hippocampus severely impairs the ability to form new long-term declarative memories—a condition known as anterograde amnesia. 
*   Patients with this damage typically have an intact working memory and remote memory (memories stored prior to the lesion). 
*   Their implicit memory processes (e.g., procedural skills) generally remain normal, but if distracted, they lose all memory of recent conscious actions.

**The Case of Patient H.M.**
A landmark case demonstrating the role of the temporal lobe in memory is that of patient H.M., who underwent bilateral surgical removal of the [[amygdala]], large portions of the hippocampal formation, and the temporal cortex to treat severe seizures. 
*   Post-surgery, H.M. maintained long-term memory for events prior to the surgery but suffered from devastating anterograde amnesia. 
*   His short-term memory and procedural memory remained intact, proving that the hippocampus is critical for the *conversion* of short-term to long-term memories, but is not the storage site for long-term memories or procedural skills.

**[[Alzheimer's Disease|Alzheimer Disease]]**
Disease processes that destroy the CA1 neurons of the hippocampus, such as Alzheimer disease, cause striking defects in short-term memory. This prevents the consolidation of new explicit memories while typically sparing older, established remote memories.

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
