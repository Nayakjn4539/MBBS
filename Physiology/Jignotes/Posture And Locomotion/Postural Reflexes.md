---
status: pending
tags: []
subject: Physiology
topic: Posture And Locomotion
up: 1244
---
# Postural Reflexes

### Overview of Postural Reflexes

Postural reflexes are involuntary, stereotyped motor responses that help maintain body posture, balance, and equilibrium against gravity during both static positions and dynamic movements. The regulation of posture and movement is achieved through a highly organized, hierarchical integration of the [[central nervous system]] (CNS) involving the spinal cord, medulla, midbrain, and cerebral cortex. 

> [!warning] Diagram Alert
> Flowchart demonstrating the hierarchical levels of integration of postural reflexes in the CNS, from spinal cord to cerebral cortex

---

### Levels of Integration of Postural Reflexes

#### 1. Spinal Integration (Spinal Cord)
The spinal cord integrates basic reflex responses and simple pattern generators for locomotion. In a spinal preparation (where the brain is severed below the medulla), these reflexes are initially lost (spinal shock) but later recover and become hyperactive.

*   **Tonic Stretch Reflex**: Essential for maintaining basic [[muscle tone]] to support the body against gravity. It provides continuous feedback via muscle spindles when a muscle is passively stretched.
*   **Positive Supporting Reaction (PSR) / Magnet Reaction**: 
    *   *Stimulus*: Tactile pressure on the sole of the foot.
    *   *Response*: Extension of the stimulated limb to form a rigid pillar to support weight against gravity. It is called the "magnet reaction" because the limb follows the withdrawing stimulus like a magnet.
*   **Negative Supporting Reaction**: Inhibition of the extensor muscles allowing the limb to flex and move, overriding the PSR.

#### 2. Medullary Integration (Medulla Oblongata)
The medulla is primarily responsible for the integration of static postural reflexes that control the tone of antigravity muscles (e.g., extensors of the lower limbs in humans). This is best studied in a [[decerebrate preparation]] (midcollicular lesion).

*   **[[Decerebrate Rigidity]]**: Exaggerated extensor tone due to the unopposed excitatory signals from the pontine reticular formation and vestibular nuclei. 
*   **Tonic Labyrinthine Reflexes**:
    *   *Receptor*: [[Otolith organs]] (maculae) in the [[vestibular apparatus]].
    *   *Stimulus*: Changes in the gravitational pull on the head (tilting of the head).
    *   *Response*: Modulates extensor muscle tone across all four limbs to maintain balance.
*   **[[Tonic Neck Reflexes]]**:
    *   *Receptor*: Muscle spindles in the neck muscles.
    *   *Stimulus*: Turning or tilting of the head relative to the trunk.
    *   *Response*: Adjusts limb posture. For instance, turning the head to one side causes extension of the limbs on that side and flexion on the contralateral side (fencer's posture).

#### 3. Midbrain Integration (Mesencephalon)
The midbrain is the integration center for the [[righting reflexes]], which are a complex series of responses designed to restore the body and head to their normal upright positions when displaced. This is observed in a midbrain preparation (section above the midbrain).

**Types of Righting Reflexes (RR)**

| Reflex Name | Stimulus | Receptor | Center | Response |
| :--- | :--- | :--- | :--- | :--- |
| **Labyrinthine Righting Reflex** | Tilting of head (effect of gravity) | Otolith organs | Midbrain | Head is kept level and upright relative to gravity. |
| **Neck Righting Reflex** | Stretch of neck muscles (head turned sideways) | Muscle spindles in neck | Midbrain | Righting of the shoulders, thorax, and eventually the pelvis to align with the head. |
| **Body on Head Righting Reflex** | Pressure on the side of the body | Cutaneous exteroceptors | Midbrain | Righting of the head to an upright position, even if the eyes are blindfolded. |
| **Body on Body Righting Reflex** | Pressure on the side of the body | Cutaneous exteroceptors | Midbrain | Righting of the body itself, even if the head is physically held sideways. |

*   **Vestibular Placing Reaction**: When a blindfolded subject is rapidly lowered toward the ground, linear acceleration (detected by vestibular receptors) causes the forelimbs/toes to extend and spread to prepare for landing.
*   **Mesencephalic Locomotion Generator**: Coordinates with the spinal central pattern generator to organize command signals for swift motor activities like running.

> **Mnemonic for Midbrain Righting Reflexes:**
> **L**ittle **N**injas **B**alance **B**etter
> **L**abyrinthine, **N**eck, **B**ody on head, **B**ody on body.

#### 4. Cortical Integration (Cerebral Cortex)
The cerebral cortex integrates the most complex, dynamic adjustments to posture, particularly those involving visual cues and rapid equilibrium restoration. These reflexes are lost in a [[decorticate preparation]] (removal of the cortex).

*   **Optical Righting Reflex**: 
    *   *Stimulus*: Visual cues indicating the body is not in an upright position.
    *   *Response*: Righting of the head and body. Requires an intact visual cortex.
*   **Hopping Reaction**: When a subject is pushed laterally while standing on one leg, they will make rapid, short hopping steps to keep the limb under the body's shifting center of gravity.
*   **Placing Reaction**: When the dorsal aspect of a foot/hand touches an edge (e.g., table edge), the limb automatically flexes and is placed firmly on the surface to establish a new, stable base of support.

---

### Summary of Motor Function Integration by Level

| Reflexes / Motor Functions | Spinal Preparation | Decerebrate Preparation | Midbrain Preparation | Decorticate Preparation |
| :--- | :---: | :---: | :---: | :---: |
| **Spinal Reflexes** (e.g., stretch, withdrawal) | ++ | + | + | + |
| **Antigravity Reflexes** (e.g., extensor rigidity) | Absent | ++ (Hyperactive) | + | + |
| **Righting Reflexes** | Absent | Absent | ++ | + |
| **Hopping & Placing Reactions** | Absent | Absent | Absent | Absent (Requires Cortex) |

*(Note: "+" indicates present and functioning, "++" indicates hyperactive due to loss of higher inhibitory control).*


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
