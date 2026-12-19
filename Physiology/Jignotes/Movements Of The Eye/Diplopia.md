---
status: pending
tags: []
subject: Physiology
topic: Movements Of The Eye
up: 1447
---

# Diplopia

Diplopia, commonly known as double vision, is a visual impairment directly associated with abnormalities in eyeball movement. Proper conjugate movement of the eyes requires highly coordinated actions of the [[extraocular muscles]] and their innervating cranial nerves; any dysfunction in this system results in the perception of two images of a single object. 

> [!warning] Diagram Alert
> Illustration showing normal conjugate eye movements versus abnormal uncoordinated eye movements leading to the visual perception of diplopia

#### Innervation of the Extraocular Muscles
To understand the pathogenesis of diplopia, it is critical to know the normal nerve supply of the extraocular muscles. The movement of the eyeball is governed by three specific cranial nerves.

| Cranial Nerve | Extraocular Muscles Innervated |
| :--- | :--- |
| **Trochlear nerve** (CN IV) | Superior oblique |
| **Abducens nerve** (CN VI) | Lateral rectus |
| **Oculomotor nerve** (CN III) | All other extraocular muscles |

*Mnemonic:* **SO4 LR6** (Superior Oblique by CN IV; Lateral Rectus by CN VI; all others by CN III). 

Any lesion, paralysis, or damage to these specific nerves or the muscles they supply creates a misalignment of the visual axes, directly precipitating diplopia.

#### Major Pathophysiological Causes of Diplopia

**1. Botulism and Toxin Exposure**
*   **Mechanism:** [[Botulinum toxin]] (produced by *Clostridium botulinum*) binds to the presynaptic membrane of the neuromuscular junction and cleaves necessary proteins (like SNAP-25 or synaptobrevin), blocking the exocytosis of [[acetylcholine]]. 
*   **Clinical Presentation:** The lack of acetylcholine release causes flaccid paralysis of the muscles. 
*   **Associated Symptoms:** Along with diplopia, affected patients typically present with [[ptosis]] (drooping eyelids), dysarthria (slurred speech), dysphonia (difficulty speaking), and [[dysphagia]] (difficulty swallowing).

**2. [[Multiple Sclerosis]] (MS)**
*   **Mechanism:** MS is a demyelinating disease characterized by the patchy loss of axonal myelin at various sites in the [[Examination of the Newborn#Nervous System|nervous system]], which significantly decreases the conduction velocity along the affected nerve fibers.
*   **Target Areas:** The disease frequently affects the pyramidal tracts, cerebellar tracts, [[optic nerve]], and the medial longitudinal fasciculus (the critical pathway coordinating conjugate eye movements).
*   **Clinical Presentation:** The disruption of the neural pathways controlling eye coordination makes diplopia a common symptom. 
*   **Associated Symptoms:** Other signs include [[optic neuritis]], ataxia (poor coordination), muscle weakness, spasticity, fatigue, and sensory abnormalities (like abnormal sensations or pain).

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
