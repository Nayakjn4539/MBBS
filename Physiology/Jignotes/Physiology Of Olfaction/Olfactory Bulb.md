---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Olfaction
up: 1488
---

# Olfactory Bulb

The olfactory bulb is a specialized, ovoid neural structure and a portion of the cerebral cortex that processes olfactory information. It is the primary relay station in the olfactory pathway, receiving direct synaptic input from the peripheral olfactory sensory neurons. 

#### Anatomical Location
* It is situated above the cribriform plate of the ethmoid bone.
* It lies directly below the orbital surface of the frontal lobe on each side of the brain.
* The unmyelinated axons of the olfactory sensory neurons form the olfactory nerve (Cranial Nerve I), which pierces the cribriform plate to enter the olfactory bulb. 

#### Cellular Architecture
The olfactory bulb contains four primary types of neurons. These are divided into principal output neurons and local interneurons.

| Neuron Type | Classification | Characteristics & Function |
| :--- | :--- | :--- |
| **Mitral cells** | Second-order neuron | Large output neurons whose axons form the bulk of the [[olfactory tract]]. |
| **Tufted cells** | Second-order neuron | Smaller output neurons whose axons also travel in the olfactory tract. |
| **Periglomerular cells** | Interneuron | Inhibitory neurons that synapse with mitral cells and tufted cells to sharpen signals. |
| **Granule cells** | Interneuron | Inhibitory neurons lacking axons that make reciprocal synapses with mitral cells and tufted cells. |

#### Olfactory Glomeruli & Synaptic Organization
> [!warning] Diagram Alert
> Basic neural circuits in the olfactory bulb showing olfactory glomeruli, mitral cells, tufted cells, granule cells, and periglomerular cells

* The axons of olfactory sensory neurons synapse on the primary dendrites of mitral cells and tufted cells to form spherical structures known as olfactory glomeruli.
* Each olfactory sensory neuron expresses only one type of odorant receptor, but all sensory neurons expressing that specific receptor converge onto one or two specific olfactory glomeruli.
* This precise convergence creates a distinct two-dimensional spatial map within the olfactory bulb that is unique to each specific odorant. 
* The olfactory system decodes this pattern of receptor-cell activity to identify the specific odorant.

#### Inhibitory Circuits and Contrast Enhancement
* **Lateral Inhibition:** The periglomerular cells and granule cells make reciprocal inhibitory synapses with the mitral cells and tufted cells. 
* These interneurons predominantly release the inhibitory neurotransmitter [[Gamma-Aminobutyric Acid|GABA]], while the sensory neurons release the excitatory neurotransmitter glutamate.
* This lateral inhibition sharpens and focuses the [[Action Potential|action potentials]] in the mitral cells and tufted cells, a process known as contrast enhancement, which is critical for fine odor discrimination.

#### Central Adaptation & Centrifugal Control
* The olfactory bulb receives heavy efferent (centrifugal) projections from the [[central nervous system]].
* Nerve fibers from the olfactory regions of the brain pass backward along the olfactory tract and terminate primarily on the granule cells.
* When stimulated, these centrifugal fibers cause the granule cells to release inhibitory signals onto the mitral cells and tufted cells.
* This strong feedback inhibition suppresses the relay of smell signals through the olfactory bulb, driving rapid adaptation to continuous odors.

#### Olfactory Output Pathways
The axons of the mitral cells and tufted cells leave the olfactory bulb and enter the olfactory tract. Notably, the olfactory system is the only sensory system that does not have an obligatory synaptic relay in the [[thalamus]] before reaching the cerebral cortex.
* As the olfactory tract approaches the base of the brain, the axons pass posteriorly through the [[lateral olfactory stria]].
* They terminate on the apical dendrites of pyramidal cells located in five major regions of the olfactory cortex.

**Mnemonic to remember the 5 regions of the Olfactory Cortex:**
***A**ll **P**eople **T**ruly **E**njoy **A**romas*
* **A** - Anterior olfactory nucleus
* **P** - Piriform cortex
* **T** - Tubercle (Olfactory tubercle)
* **E** - Entorhinal cortex (processes olfactory memories)
* **A** - [[Amygdala]] (mediates emotional responses to olfactory stimuli)

#### Accessory Olfactory Bulb
* In some mammals and humans, a specialized parallel system exists for the perception of pheromones.
* Sensory neurons from the [[vomeronasal organ]] project to a distinct structure called the [[Olfactory Bulb#Accessory Olfactory Bulb|accessory olfactory bulb]].
* The mitral cells of the accessory olfactory bulb send their axons via the medial olfactory stria to project primarily to the amygdala and Adrenal Gland, regions heavily involved in reproduction and ingestive behavior.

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
