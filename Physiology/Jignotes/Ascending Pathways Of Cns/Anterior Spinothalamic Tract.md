---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1168
---

# Anterior Spinothalamic Tract

### Overview of the Anterior Spinothalamic Tract

The anterior spinothalamic tract (also known as the ventral spinothalamic tract) is a crucial ascending sensory pathway within the [[central nervous system]] (CNS). It is a component of the broader [[anterolateral system]], functioning in parallel with the [[lateral spinothalamic tract]].

**Primary Modalities Carried:**
*   Crude touch (non-discriminative touch)
*   Firm pressure

> [!warning] Diagram Alert
> pathway of the anterior spinothalamic tract from peripheral receptors to the primary somatosensory cortex showing decussation at the anterior white commissure

---

### Neuronal Pathway and Anatomy

The pathway of the anterior spinothalamic tract follows a classic three-neuron relay system from the periphery to the cerebral cortex.

| Neuron Order | Cell Body Location | Axon Trajectory | Termination / Synapse |
| :--- | :--- | :--- | :--- |
| **First-order neuron** | [[Dorsal root ganglion]] (DRG) | Enters the spinal cord via the dorsal root. Axons may ascend or descend 1-2 segments in Lissauer's tract before entering the gray matter. | Synapses on second-order neurons in the dorsal horn of the spinal cord. |
| **Second-order neuron** | Dorsal horn (mainly Laminae I, IV, V, and VI) | Axons decussate (cross the midline) immediately at or near their entry level via the anterior white commissure. They then ascend through the anterior funiculus of the spinal cord. | Synapses in the ventral posterior lateral nucleus (VPL nucleus) of the [[thalamus]]. |
| **Third-order neuron** | VPL nucleus of the thalamus | Axons ascend through the posterior limb of the internal capsule and the corona radiata. | Terminates in the [[primary somatosensory cortex]] (Brodmann areas 3, 1, and 2) in the postcentral gyrus of the parietal lobe. |

### Key Characteristics of the Tract

*   **Decussation Level:** The fibers of the anterior spinothalamic tract cross over to the opposite side at the level of the spinal cord (via the anterior white commissure).
*   **Somatotopic Organization:** The ascending tract is somatotopically organized in the spinal cord and thalamus. Sacral and lumbar fibers are pushed laterally, while cervical and thoracic fibers are situated more medially.
*   **Parallel Processing:** While the anterior spinothalamic tract transmits crude touch, fine/discriminative touch is transmitted simultaneously via the dorsal column-medial lemniscus pathway. 

---

### Clinical Application and Pathophysiology

#### 1. Unilateral Spinal Cord Lesion ([[Brown-Séquard Syndrome]])
A hemisection of the spinal cord interrupts the anterior spinothalamic tract on one side. 
*   **Deficit:** Because the second-order fibers decussate at the level of the spinal cord, a unilateral lesion produces a **contralateral loss** of crude touch and pressure sensation several segments below the level of the lesion.
*   *Note:* The clinical loss of crude touch is rarely complete because discriminative touch pathways (via the uncrossed ipsilateral dorsal column) often compensate, making crude touch deficits harder to detect clinically than the loss of pain and temperature (lateral spinothalamic tract).

#### 2. Syringomyelia
*   **Pathology:** A cystic cavity (syrinx) forms within the central canal of the spinal cord.
*   **Deficit:** As the syrinx expands, it compresses and damages the crossing fibers in the anterior white commissure. 
*   **Presentation:** This results in a bilateral, symmetrical loss of anterolateral system modalities (crude touch, pressure, pain, and temperature) in a "cape-like" distribution over the arms and shoulders.

---

### Memory Aid / Mnemonic

To remember the division of the anterolateral system:
**"Lateral is Lethal, Anterior is A-touch"**
*   **L**ateral spinothalamic tract = **P**ain and **T**emperature (Lethal/hot)
*   **A**nterior spinothalamic tract = **C**rude touch and **P**ressure 

Alternatively:
**PTL** and **CPA**
*   **P**ain & **T**emperature = **L**ateral
*   **C**rude touch & **P**ressure = **A**nterior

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
