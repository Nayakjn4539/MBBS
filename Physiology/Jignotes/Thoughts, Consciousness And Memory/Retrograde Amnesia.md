---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1406
---

# Retrograde Amnesia

### Definition
Retrograde amnesia is defined as the loss of memory access to events, information, and skills learned *prior* to an injury or disease that caused the amnesia. It is essentially the inability to recall memories from the past.

### Key Characteristics
* **Temporal Gradient:** There is often a loss of memory for the events immediately preceding the trigger or trauma, which can encompass many days preceding the event.
* **Sparing of Remote Memories:** Older, deeply established remote memories generally remain completely intact.
* **Association with Anterograde Amnesia:** It frequently occurs alongside [[anterograde amnesia]] (the inability to create new memories), although they can present independently depending on the exact location of the brain lesion.

### Etiology
Common triggers and neuropathological conditions leading to retrograde amnesia include:
* Brain concussion
* Electroshock therapy
* Hippocampal lesions
* Thalamic lesions

### Pathophysiology and Anatomical Correlates
The physiologic process of memory involves not only the initial storing of memories but also the active capability to properly "search" for and retrieve the memory at a later date. 

| Brain Structure | Role & Effect of Lesion |
| :--- | :--- |
| **[[Hippocampus]]** | Hippocampal lesions frequently result in some degree of retrograde amnesia occurring concurrently with anterograde amnesia. This suggests that these two types of memory loss share partially related mechanisms and that the hippocampus is involved in the broader memory network. |
| **[[Thalamus]]** | Damage localized to specific thalamic areas can lead specifically to retrograde amnesia without causing significant anterograde amnesia. The thalamus is theorized to play a critical role in helping the brain "search" the memory storehouses to effectively "read out" previously stored memories. |

> [!warning] Diagram Alert
> flowchart showing the normal memory retrieval process involving the thalamus searching memory storehouses, compared to a disrupted pathway leading to retrograde amnesia

### Memory Consolidation Failure
For a [[short-term memory]] to be effectively converted into a [[long-term memory]] that can be recalled weeks or years later, it must become consolidated—a process requiring chemical, physical, and anatomical changes in neuronal synapses. 
* If a strong sensory impression is immediately followed by a highly disruptive neurological event (such as a brain concussion or electroshock therapy), the dynamic function of the brain is temporarily blocked.
* Because the newly formed memories did not have the 5 to 10 minutes minimal time (or up to 1 hour) required for strong consolidation, they are entirely lost. 
* This prevention of [[memory consolidation]] manifests as retrograde amnesia for the period immediately preceding the trauma.

### Mnemonic
To easily recall the mechanism of Retrograde Amnesia, remember **RETRO**:
**R**ecall
**E**rased
**T**hrough
**R**ecent
**O**ccurrences (A recent shock or trauma wipes out access to past memories!)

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
