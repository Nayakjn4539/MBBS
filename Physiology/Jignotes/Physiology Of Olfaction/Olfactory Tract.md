---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1491
---

# Olfactory Tract

### Formation of the Olfactory Tract
The Olfactory Tract is a critical component of the central Olfactory Pathway, serving as the primary transmission cable that carries odor information from the peripheral structures to the brain.
*   **Origin:** The tract is primarily formed by the bundled axons of second-order neurons, specifically the Mitral Cells and Tufted Cells, which originate within the [[Olfactory Bulb]].
*   **Initial Pathway:** As the axons of these cells leave the Olfactory Bulb, they pass posteriorly to form the Olfactory Tract. 
*   **Anterior Olfactory Nucleus:** Contained within the tract itself is a cluster of neurons known as the Anterior Olfactory Nucleus. This nucleus receives input from the Olfactory Bulb and sends projections across the midline via the [[Anterior Commissure]] to the contralateral Olfactory Bulb, allowing for cross-communication between the two hemispheres.

> [!warning] Diagram Alert
> Flowchart tracing the olfactory pathway from the olfactory bulb through the lateral and medial olfactory striae, terminating in the various regions of the olfactory cortex and extending to the thalamus and orbitofrontal cortex

### Divisions of the Olfactory Tract
As the Olfactory Tract approaches the base of the brain, it bifurcates (splits) into two major pathways:
1.  **[[Lateral Olfactory Stria]]:** The primary route for olfactory information. The axons within this stria terminate on the apical dendrites of pyramidal cells in the five major regions of the [[Primary Olfactory Cortex]].
2.  **Medial Olfactory Stria:** Carries projections directed toward the [[Amygdala]] and the Basal Forebrain, structures that are intricately connected to the [[Limbic System]].

### The Olfactory Cortex
Unlike other sensory systems, the Olfactory Pathway is highly unique because it **does not have an obligatory synaptic relay in the thalamus** before reaching the cerebral cortex. The Lateral Olfactory Stria projects directly to five distinct regions collectively known as the Primary Olfactory Cortex.

| Region of Olfactory Cortex | Primary Function / Significance |
| :--- | :--- |
| **Anterior Olfactory Nucleus** | Interconnects the two olfactory bulbs via the Anterior Commissure. |
| **Olfactory Tubercle** | Projects to the [[Thalamus]]; involved in integrating olfactory signals with reward and behavior. |
| **Piriform Cortex** | The largest area of the olfactory cortex; essential for initial odor perception and discrimination. |
| **Amygdala** | Integrates olfactory stimuli with emotions, mediating emotional and behavioral responses to smell. |
| **Entorhinal Cortex** | Relays information to the [[Hippocampus]]; strictly concerned with encoding and retrieving **olfactory memories**. |

*Mnemonic to remember the 5 regions of the Olfactory Cortex:*
**A**ll **O**ld **P**irates **A**lways **E**xplore
*   **A**nterior olfactory nucleus
*   **O**lfactory tubercle
*   **P**iriform cortex
*   **A**mygdala
*   **E**ntorhinal cortex

### Higher Cortical Projections
After initial processing in the Primary Olfactory Cortex, olfactory information is distributed to higher cortical centers for conscious perception and integration:
*   **Direct Frontal Projections:** Information travels directly to the Frontal Cortex for conscious discrimination of odors.
*   **Thalamic Relay:** Information is routed to the Mediodorsal Nucleus of the Thalamus, which then projects to the Orbitofrontal Cortex. This pathway is vital for the conscious perception, discrimination, and integration of smell with taste (to create the perception of flavor).
*   **Limbic System Integration:** The robust pathways to the Amygdala and Hippocampus (via the Entorhinal Cortex) explain why certain smells can instantly trigger powerful emotional responses and vivid memories.

### Centrifugal Control (Feedback Inhibition)
The central nervous system maintains direct modulatory control over the incoming sensory information at the level of the Olfactory Bulb.
*   **Efferent Nerve Fibers:** Nerve fibers originating in the central olfactory regions of the brain pass in an outward (centrifugal) direction back through the Olfactory Tract to the Olfactory Bulb.
*   **Mechanism of Action:** These centrifugal fibers terminate on small, inhibitory Granule Cells located among the Mitral Cells and Tufted Cells.
*   **Physiological Purpose:** By stimulating these inhibitory interneurons, the central nervous system provides strong feedback inhibition that suppresses the relay of weaker olfactory signals. This lateral inhibition acts to "sharpen" the signal, greatly enhancing a person's specific ability to distinguish one distinct odor from another in a complex environment.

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
