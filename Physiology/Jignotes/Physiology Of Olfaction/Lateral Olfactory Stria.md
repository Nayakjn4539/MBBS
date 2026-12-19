---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1492
---

# Lateral Olfactory Stria

The lateral olfactory stria is a major bundle of nerve fibers in the olfactory pathway that carries sensory information from the [[olfactory bulb]] directly to the olfactory cortex. 

#### Origin and Pathway
*   **Origin:** The axons of the mitral cells and tufted cells (the second-order neurons located in the olfactory bulb) exit the bulb and pass posteriorly.
*   **Tract:** These axons travel together to form the [[olfactory tract]]. As the tract approaches the base of the brain, it divides into the lateral olfactory stria and the medial olfactory stria.
*   **Termination:** Fibers of the lateral olfactory stria terminate directly on the apical dendrites of pyramidal cells located in the [[primary olfactory cortex]].

> [!warning] Diagram Alert
> pathway of the lateral olfactory stria from the mitral and tufted cells in the olfactory bulb projecting to the five regions of the olfactory cortex

#### Target Regions in the Olfactory Cortex
The lateral olfactory stria projects to five major regions of the olfactory cortex:

1.  **Anterior olfactory nucleus**: Projects to the contralateral olfactory bulb via the [[anterior commissure]] and plays a role in interhemispheric communication.
2.  **Piriform cortex**: The largest area of the olfactory cortex, primarily responsible for the conscious discrimination and perception of odors.
3.  **Olfactory tubercle**: Involved in odor-guided behaviors, motivation, and reward pathways.
4.  **Entorhinal cortex**: Relays olfactory information directly to the [[hippocampus]], playing a critical role in olfactory memory (associating specific odors with past events).
5.  **[[Amygdala]]**: Processes the emotional and affective responses to olfactory stimuli (e.g., emotional aversions, fear, or pleasure associated with a smell).

**Mnemonic for the 5 projection targets of the lateral olfactory stria:**
**"A P O E A"** → **A**ll **P**eople **O**ften **E**njoy **A**romas
*   **A**nterior olfactory nucleus
*   **P**iriform cortex
*   **O**lfactory tubercle
*   **E**ntorhinal cortex
*   **A**mygdala

#### Higher-Order Processing and Functional Significance
From these initial five cortical regions, olfactory information is further relayed to other parts of the brain for complex integration and response:

| Target Center | Pathway Origin | Functional Significance |
| :--- | :--- | :--- |
| **Orbitofrontal cortex** and **Frontal cortex** | Piriform cortex, Mediodorsal nucleus of the thalamus | Conscious discrimination and perception of odor identity. |
| **Hypothalamus** | Amygdala | Autonomic responses to smell (e.g., salivation, appetite regulation, mating behaviors, nausea). |
| **Hippocampus** | Entorhinal cortex | Formation and retrieval of spatial and episodic memories evoked by smells. |

#### Clinical and Physiological Significance
*   **Absence of an Obligatory Thalamic Relay:** The olfactory system is the only major sensory system in the human body that does **not** have an obligatory synaptic relay in the [[thalamus]] before its signals reach the cerebral cortex. However, information does eventually reach the thalamus (specifically the mediodorsal nucleus) *after* cortical processing, which then relays it to the [[prefrontal cortex]] and orbitofrontal cortex for conscious odor analysis.
*   **Dysosmia and [[Anosmia]]:** Damage to the olfactory pathway, including the lateral olfactory stria via trauma or tumors (e.g., [[meningioma]]), can lead to anosmia (complete loss of smell) or dysosmia (distorted sense of smell).
*   **Uncinate seizures:** Epileptic activity originating in the medial temporal lobe (where the amygdala and entorhinal cortex are located) can cause an aura of a disagreeable odor (e.g., burning rubber) prior to a seizure.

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
