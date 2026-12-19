---
status: pending
tags: []
subject: Physiology
topic: Thoughts, Consciousness And Memory
up: 1395
---

# Short-term Memory

### Definition and Overview
Short-term memory is the temporary retention of learned information and experiences that lasts for a very brief period, typically ranging from a few seconds to a few minutes (or up to a few hours). 

*   It is typified by the ability to recall **7 to 10 discrete facts** (such as numerals in a telephone number).
*   The memory trace lasts only as long as the individual continues to actively think about or rehearse the facts. 
*   Unlike [[long-term memory]], short-term memory traces are highly vulnerable and subject to disruption by trauma, sudden general anesthesia, or electroshock therapy.

### Working Memory (A Specialized Form)
[[Working memory]] is a specialized functional subtype of short-term memory that keeps information readily available while an individual plans actions, makes decisions, or executes intellectual reasoning.
*   **Function:** It holds data temporarily until a specific task or stage of a problem is resolved, after which the memory is terminated.
*   **Key Center:** The [[prefrontal cortex]] is the primary brain center for working memory.
*   **Components:** 
    *   *Verbal component:* Retains verbal and language-based memory.
    *   *Visuospatial component:* Retains visual and spatial aspects of objects (spatial short-term memory).

---

### Physiological Mechanisms of Short-Term Memory
Short-term memory relies on dynamic, temporary physiological changes rather than permanent structural and anatomical modifications. Two major physiological theories explain this phenomenon:

1.  **Reverberating Neuronal Circuits:**
    *   Continual neural electrical activity circles around a temporary memory trace within a closed loop of interconnected reverberating neurons. As long as the circuit remains active, the memory is maintained.
2.  **Presynaptic Facilitation and Inhibition:**
    *   Occurs at synapses located on terminal nerve fibrils.
    *   The secretion of specific neurotransmitter chemicals at these terminals causes temporary facilitation or inhibition of synaptic transmission that lasts for seconds to several minutes, creating a short-term memory trace.

> [!warning] Diagram Alert
> flowchart showing the reverberating neuronal circuits and presynaptic facilitation underlying short-term memory traces

---

### Memory Consolidation
Consolidation is the critical process through which a fragile short-term memory is converted into a stable, structurally fixed long-term memory.

*   **Timeframe:** Requires **5 to 10 minutes** for minimal consolidation and **1 hour or more** for strong consolidation.
*   **Mechanism:** Involves actual structural changes, specifically the synthesis of [[Transcription|messenger RNA]] (mRNA) and the formation of new proteins in the neurons, altering synaptic strength.
*   **Role of Rehearsal:** The brain has a natural tendency to mentally rehearse newfound information. Repeated rehearsal accelerates and potentiates the transfer of information, firmly fixing the memory stores. 
*   **Codification:** During consolidation, new memories are compared with older memories and codified into different classes of information to allow for easy searching and retrieval later.

---

### Brain Areas Involved in Short-Term Memory
| Brain Structure | Role in Memory Processing |
| :--- | :--- |
| **[[Hippocampus]]** | Crucial for processing and consolidating short-term memory into declarative long-term memory. |
| **Medial Temporal Lobe** | Works alongside the hippocampus to facilitate the retention and formation of declarative memories. |
| **Prefrontal Cortex** | The primary anatomical seat of working memory. |

---

### Clinical Significance and Abnormalities

*   **[[Anterograde Amnesia]]:**
    *   Bilateral destruction or surgical removal of the hippocampus and surrounding medial temporal cortex results in a devastating inability to form new long-term declarative memories.
    *   Patients retain their short-term/working memory (they can hold a conversation if not distracted) and their remote, pre-lesion memories, but cannot consolidate new information.
*   **[[Alzheimer's disease]]:**
    *   A neurodegenerative disorder characterized by the severe loss of cholinergic neurons (especially from the nucleus basalis of Meynert). 
    *   The disease classically presents in its earliest stages with a pronounced loss of short-term memory and progressive forgetfulness before affecting other cognitive functions.
*   **Retrograde Amnesia via Trauma:** 
    *   Because short-term memory relies on active electrical signaling, events like a brain concussion or electroshock therapy can wipe out the electrical activity, preventing consolidation and causing memory loss for the events immediately preceding the trauma.

> **Mnemonic for Short-Term Memory characteristics:**
> **STAMP**
> **S**econds to minutes in duration
> **T**rauma easily disrupts it
> **A**natomical changes are absent (relies on electrical/chemical shifts)
> **M**edial temporal lobe / Hippocampus consolidates it
> **P**refrontal cortex houses the "working" component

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
