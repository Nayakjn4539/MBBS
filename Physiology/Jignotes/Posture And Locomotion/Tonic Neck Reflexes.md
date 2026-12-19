---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1246
---
# Tonic Neck Reflexes

### Overview of Tonic Neck Reflexes

Tonic neck reflexes are a category of static postural reflexes that are integrated primarily within the medulla of the brainstem. They are essential components of the motor system responsible for the subconscious regulation of posture and movement, specifically adjusting the muscle tone of the limbs in response to changes in the position of the head and neck. 

These reflexes are heavily accentuated in clinical or experimental settings involving a midcollicular lesion, which produces [[decerebrate rigidity]].

> [!warning] Diagram Alert
> A schematic flowchart showing the reflex arc of the tonic neck reflex, from the muscle spindle receptors in the neck, integrating in the medulla, and sending efferent signals to the limb extensor and flexor muscles

### Mechanism and Reflex Arc

The execution of neck-related postural reflexes relies on a well-defined neural circuit:
*   **Stimulus:** Bending, turning, or stretching of the neck muscles.
*   **Receptors:** Muscle spindles located within the cervical (neck) musculature detect the stretch.
*   **Integrating Center:** 
    *   *Static Posture:* Medulla (for tonic neck reflexes).
    *   *Active Righting:* Midbrain (for the neck righting reflex).
*   **Response:** Coordinated adjustments in limb muscle tone (flexion or extension) to support the body against gravity and maintain balance.

### Medullary vs. Midbrain Neck Reflexes

While multiple reflexes originate from the neck, they integrate at different levels of the neuraxis to serve distinct postural functions.

| Reflex Type | Integrating Center | Stimulus | Receptors | Motor Response |
| :--- | :--- | :--- | :--- | :--- |
| **Tonic Neck Reflexes** | Medulla | Alteration of head/neck position | Muscle spindles | Static adjustments of limb extensor/flexor tone to maintain posture. |
| **Neck Righting Reflex** | Midbrain | Stretch of neck muscle | Muscle spindles | Sequential righting (realignment) of the shoulders, thorax, and then the pelvis. |

---

*(Note: The following detailed descriptions of ATNR and STNR are not found in the provided sources and represent external medical knowledge. You may want to independently verify this information.)*

### Subtypes of Tonic Neck Reflexes (External Knowledge)

In clinical pediatrics and neurology, tonic neck reflexes are broadly divided into two specific patterns:

**1. Asymmetrical Tonic Neck Reflex (ATNR)**
*   **Also known as:** The "Fencer's Posture."
*   **Trigger:** Turning the head to one side.
*   **Response:** Extension of the upper and lower limbs on the side the face is pointing towards, coupled with flexion of the limbs on the contralateral (occipital) side.

**2. Symmetrical Tonic Neck Reflex (STNR)**
*   **Trigger:** Flexion or extension of the neck (looking up or down).
*   **Response:** 
    *   *Neck Flexion (chin to chest):* Flexion of the upper limbs and extension of the lower limbs.
    *   *Neck Extension (looking up):* Extension of the upper limbs and flexion of the lower limbs.

> **Mnemonic for ATNR:** 
> **A**lways **T**urn & **N**ever **R**etract! 
> *(When the head **Turns**, the arm on that side **Never Retracts**—it extends like a fencer!)*

### Clinical Significance

*   **[[Decerebrate Preparation]]:** In conditions where higher cortical control is severed (such as a midcollicular lesion), the medullary reflexes, including tonic neck reflexes and tonic labyrinthine reflexes, are highly exaggerated, leading to profound extensor rigidity. 
*   **Developmental Integration:** In a healthy human, these reflexes are prominent in infancy but are suppressed (integrated) by higher cortical centers as the [[central nervous system]] matures.
*   **Neurological Pathology:** The re-emergence or persistence of obligate tonic neck reflexes in an older child or adult is a severe pathological sign. It indicates an upper motor neuron lesion, loss of cortical inhibition, or severe brainstem injury.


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
