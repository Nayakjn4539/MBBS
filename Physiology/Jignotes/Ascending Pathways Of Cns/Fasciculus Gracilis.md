---
status: pending
tags: []
subject: Physiology
topic: Ascending Pathways Of Cns
up: 1164
---

# Fasciculus Gracilis

The fasciculus gracilis (also historically known as the Tract of Goll) is a major ascending tract within the [[central nervous system]] (CNS). It forms the medial portion of the dorsal column of the spinal cord and plays a critical role in the dorsal column-medial lemniscal pathway (DCML). 

#### Primary Functions and Sensory Modalities
The primary role of the fasciculus gracilis is to transmit specialized sensory information from the lower extremities and the lower trunk (below spinal level T6). The modalities carried include:
*   **Conscious proprioception**: Awareness of body position in space.
*   **Discriminatory touch** (Fine touch): Ability to localize exact touch and perceive texture.
*   **Vibration sense**: Detection of mechanical vibrations.
*   **[[Visceral pain]]**: A major visceral nociceptive pathway from the pelvis involves second-order neurons in the lumbosacral spinal cord that send axons up through the fasciculus gracilis.

#### Anatomical Course
The journey of the sensory signals traveling via the fasciculus gracilis follows a classic three-neuron relay system characteristic of the dorsal column pathways:

1.  **First-Order Neurons**: 
    *   The cell bodies are located in the dorsal root ganglia (DRG).
    *   Sensory fibers enter the spinal cord and immediately join the ipsilateral dorsal column without synapsing.
    *   Fibers from the sacral, lumbar, and lower thoracic levels (below T6) take a medial position, forming the fasciculus gracilis. 
2.  **Second-Order Neurons**: 
    *   The first-order axons ascend ipsilaterally all the way to the lower medulla, where they terminate and synapse in the nucleus gracilis.
    *   From the nucleus gracilis, the second-order axons decussate (cross to the opposite side) as internal arcuate fibers to form the medial lemniscus.
3.  **Third-Order Neurons**: 
    *   The medial lemniscus ascends through the brainstem to synapse in the [[ventral posterolateral nucleus]] (VPL) of the [[thalamus]].
    *   Third-order neurons then project to the primary somatosensory cortex in the postcentral gyrus of the parietal lobe.

> [!warning] Diagram Alert
> cross-section of the spinal cord showing the ascending tracts, highlighting the medial location of the fasciculus gracilis in the dorsal column

#### Comparison: Fasciculus Gracilis vs. Fasciculus Cuneatus
Both tracts form the dorsal column, but they differ based on the anatomical region they serve. 

| Feature | Fasciculus Gracilis | [[Fasciculus Cuneatus]] |
| :--- | :--- | :--- |
| **Location in Dorsal Column** | Medial | Lateral |
| **Spinal Levels Represented** | Sacral, Lumbar, Lower Thoracic (Below T6) | Upper Thoracic, Cervical (Above T6) |
| **Body Regions Served** | Lower limbs and lower trunk | Upper limbs and upper trunk |
| **Termination Point** | Nucleus Gracilis in the medulla | Nucleus Cuneatus in the medulla |

#### Clinical Significance and Lesions
Because the fasciculus gracilis ascends uncrossed in the spinal cord, lesions will produce specific ipsilateral or contralateral deficits depending on the level of the injury.

*   **Spinal Cord Lesions**: Damage to the fasciculus gracilis in the spinal cord results in an **ipsilateral loss** of fine touch, vibration sense, and proprioception below the level of the lesion.
*   **Brainstem Lesions**: Lesions above the decussation in the medulla (affecting the medial lemniscus) result in **contralateral loss** of these same sensations.
*   **Sensory Ataxia**: Loss of conscious proprioception leads to an uncoordinated, stomping gait. Patients rely heavily on visual cues to guide their movement. 
*   **Romberg Sign**: A clinical test used to evaluate dorsal column integrity. The patient is asked to stand with feet together and close their eyes. If the patient sways or falls when the eyes are closed, it is a positive Romberg sign, indicating a defect in the proprioceptive pathways.

> **Mnemonic for Dorsal Columns**
> **G**racilis is for the **G**round (it carries sensations from the legs/lower body which touch the ground).
> **C**uneatus is for the **C**eiling (it carries sensations from the arms/upper body). 
> *Alternatively: A ballerina is **Graceful** with her legs.*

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
