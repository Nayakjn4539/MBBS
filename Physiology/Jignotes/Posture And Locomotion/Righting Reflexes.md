---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1247
---

# Righting Reflexes

Righting reflexes are a group of complex [[postural reflexes]] designed to maintain or restore the normal upright posture and equilibrium of the body. When an organism is thrown off balance or placed on its side or back, these reflexes trigger a rapid, sequential series of corrective movements to bring the head, trunk, and limbs back to their normal anatomical alignment. 

#### Centers of Integration
*   **Midbrain**: Acts as the primary integration center for most of the classical righting reflexes.
*   **Spinal cord**: Integrates basic, rudimentary righting attempts.

#### Types of Righting Reflexes

The correction of posture occurs in a sequential manner, mediated by multiple specific sensory receptors and reflex arcs working in tandem:

**1. Labyrinthine Righting Reflex**
*   **Stimulus:** Tilting of the head (changes in the effect of gravity).
*   **Receptors:** [[Otolith organs]] located within the [[vestibular apparatus]].
*   **Center:** Midbrain.
*   **Response:** Reflexive contraction of neck muscles to keep the head level with the horizontal plane, independent of the body's current position.

**2. Neck Righting Reflex**
*   **Stimulus:** Stretch of the neck muscles (which occurs when the head is successfully righted by the labyrinthine reflex, but the body is still tilted).
*   **Receptors:** Muscle spindles located in the neck.
*   **Center:** Midbrain.
*   **Response:** Sequential righting of the shoulders, followed by the thorax, and then the pelvis. It effectively realigns the body with the head.

**3. Body Righting Reflexes**
These reflexes are mediated by the sensation of pressure against the surface of the body.
*   **Body on Head Righting Reflex**:
    *   **Stimulus:** Unequal pressure applied on the side of the body.
    *   **Receptors:** Exteroceptors (touch and pressure receptors in the skin).
    *   **Center:** Midbrain.
    *   **Response:** Triggers the righting of the head (this reflex can right the head even if the vestibular apparatus is non-functional).
*   **Body on Body Righting Reflex**:
    *   **Stimulus:** Unequal pressure applied on the side of the body.
    *   **Receptors:** Exteroceptors.
    *   **Center:** Midbrain.
    *   **Response:** Induces the righting of the body itself, even if the head is artificially held sideways.

**4. Cord Righting Reflex**
*   **Center:** Spinal cord.
*   **Mechanism:** When a spinal animal is laid on its side, it produces uncoordinated movements to try to raise itself to a standing position. 
*   **Significance:** This demonstrates that some basic, complex reflex circuits associated with posture are integrated locally within the spinal cord.

> [!warning] Diagram Alert
> Flowchart illustrating the sequential activation of righting reflexes starting from tilting of the head to the labyrinthine reflex leveling the head, progressing to neck muscle stretch activating the neck righting reflex, and concluding with the full alignment of the thorax and pelvis

#### Summary Table of Midbrain Righting Reflexes

| Reflex | Stimulus | Receptors | Center | Responses |
| :--- | :--- | :--- | :--- | :--- |
| **Labyrinthine Righting Reflex** | Tilting of head (effect of gravity) | Otolith organs | Midbrain | Head kept level |
| **Neck Righting Reflex** | Stretch of neck muscle | Muscle spindles | Midbrain | Righting of shoulders, thorax, and then pelvis |
| **Body on Head Righting Reflex** | Pressure on the side of the body | Exteroceptors | Midbrain | Righting of head |
| **Body on Body Righting Reflex** | Pressure on the side of the body | Exteroceptors | Midbrain | Righting of body even when head is held sideways |

*Mnemonic:*
To remember the sequence and primary reflexes for righting: **L**ittle **N**ecks **B**end **B**ack
*   **L**abyrinthine (rights the head via gravity)
*   **N**eck (rights the body to follow the head)
*   **B**ody on head (rights the head via touch)
*   **B**ody on body (rights the body via touch)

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
