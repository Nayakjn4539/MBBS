---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1159
---

# Ascending Pathways

### Ascending Pathways of CNS

Ascending pathways are the neural tracts that carry sensory information from the peripheral receptors to the higher centers of the [[Central Nervous System]] (CNS), primarily the [[thalamus]] and the cerebral cortex. They convey somatic sensations such as touch, pressure, pain, temperature, and proprioception.

The two major ascending systems in the spinal cord are:
1. **Dorsal Column-Medial Lemniscus Pathway**
2. **[[Anterolateral System]]** (comprising the spinothalamic tracts)

---

### 1. Dorsal Column-Medial Lemniscus Pathway
This pathway is primarily responsible for transmitting highly localized and refined sensory information. 

#### Sensations Carried
*   **Discriminatory touch** (fine touch)
*   **Proprioception** (conscious awareness of body position)
*   **Vibration**
*   **Stereognosis** (ability to recognize objects by touch)

#### Pathway Tracing
*   **First-order neurons**: The cell bodies are located in the **[[Dorsal Root Ganglion]] (DRG)**. Their large, myelinated axons enter the spinal cord via the dorsal root and ascend ipsilaterally in the **dorsal column** of the spinal cord.
    *   Fibers from the lower body and legs ascend in the medial **[[fasciculus gracilis]]**.
    *   Fibers from the upper body and arms ascend in the lateral **[[fasciculus cuneatus]]**.
*   **Second-order neurons**: The first-order neurons synapse in the caudal medulla at the **nucleus gracilis** and **nucleus cuneatus**. The axons of these second-order neurons cross the midline (**decussate**) forming the **internal arcuate fibers**, and then ascend through the brainstem as the **medial lemniscus**.
*   **Third-order neurons**: The medial lemniscus fibers synapse in the **Ventral Posterolateral (VPL) nucleus** of the thalamus. From the thalamus, the third-order neurons project via the internal capsule to the **[[primary somatosensory cortex]]** in the postcentral gyrus.

> [!warning] Diagram Alert
> Pathway tracing of the Dorsal Column-Medial Lemniscus Pathway showing first, second, and third-order neurons and decussation at the medulla

---

### 2. Anterolateral System (Spinothalamic Tracts)
This system transmits sensory modalities that do not require highly discrete localization or fine discrimination.

#### Sensations Carried
*   **Pain**
*   **Temperature** (warmth and cold)
*   **Crude touch** 
*   **Pressure**

*Note: The **[[anterior spinothalamic tract]]** mainly carries crude touch and pressure, while the **[[lateral spinothalamic tract]]** carries pain and temperature.*

#### Pathway Tracing
*   **First-order neurons**: Cell bodies are located in the **Dorsal Root Ganglion**. The axons enter the spinal cord and ascend or descend 1-2 segments in **Lissauer's tract** before synapsing with second-order neurons in the **dorsal horn** of the spinal cord (specifically in laminae such as the [[substantia gelatinosa]]).
*   **Second-order neurons**: The cell bodies are in the dorsal horn. Their axons cross the midline (**decussate**) at the *same spinal segment* through the anterior white commissure and ascend in the anterolateral white matter as the **spinothalamic tract**.
*   **Third-order neurons**: The spinothalamic tract ascends to synapse in the **VPL nucleus** of the thalamus. Axons of the third-order neurons then project to the **primary somatosensory cortex**.

> [!warning] Diagram Alert
> Pathway tracing of the Anterolateral System / Spinothalamic Tract showing decussation at the spinal cord level

---

### Comparison of Major Ascending Pathways

| Feature | Dorsal Column-Medial Lemniscus Pathway | Anterolateral System |
| :--- | :--- | :--- |
| **Sensations Carried** | Fine touch, proprioception, vibration, stereognosis | Pain, temperature, crude touch, pressure |
| **Level of Crossing Over** | Medulla | Spinal cord (at the segment of entry) |
| **Distribution in Spinal Cord** | Ipsilateral | Contralateral |
| **First-Order Synapse** | Nucleus gracilis/cuneatus (Medulla) | Dorsal horn (Spinal cord) |

---

### Clinical Aspects and Sensory Abnormalities

#### [[Brown-Séquard Syndrome]] (Hemisection of the Spinal Cord)
A unilateral lesion (hemisection) of the spinal cord perfectly illustrates the anatomical differences in the crossing over of the two major pathways, resulting in a unique clinical presentation known as **[[dissociated anesthesia]]**:
*   **Ipsilateral Loss**: Loss of fine touch, vibration, and proprioception below the level of the lesion (due to damage to the uncrossed dorsal columns).
*   **Contralateral Loss**: Loss of pain and temperature sensation below the level of the lesion (due to damage to the crossed spinothalamic tract).

#### Definitions of Sensory Abnormalities
*   **Anesthesia**: Complete loss of all sensations.
*   **Dissociated anesthesia**: Loss of some sensations (e.g., pain and temperature) with the preservation of others (e.g., fine touch and proprioception), typically seen in spinal cord lesions like [[syringomyelia]] or Brown-Séquard syndrome.
*   **Hyperesthesia**: Increased sensitivity to sensory stimuli.
*   **Alloesthesia** (or Allesthesia): Sensation of a stimulus is perceived at a site remote from the point of stimulation.
*   **Paresthesia**: Abnormal, spontaneous sensations such as tingling, burning, or "pins and needles."
*   **Allodynia**: Non-painful stimulus causing a painful sensation.
*   **Agraphesthesia**: Inability to recognize letters or numbers traced on the skin.
*   **Astereognosis**: Inability to identify an object by active touch of the hands without other sensory input.

#### Romberg Sign
A clinical test to assess the integrity of the dorsal column pathway (conscious proprioception). The patient is asked to stand with feet together and close their eyes. A **positive Romberg sign** occurs when the patient loses their balance and sways or falls upon closing their eyes, indicating a deficit in proprioceptive input.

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
