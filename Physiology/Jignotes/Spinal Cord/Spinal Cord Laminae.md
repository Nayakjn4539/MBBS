---
status: pending
tags: []
subject: Physiology
topic: Spinal Cord
up: 1156
---
# Spinal Cord Laminae

### Spinal Cord Laminae (Rexed Laminae)

The gray matter of the spinal cord is organized into distinct cytoarchitectural layers called Rexed laminae, first described by Bror Rexed in 1954. This structural arrangement groups neurons according to their functional specificities and the types of nerve fibers terminating on them. 

#### **Dorsal Horn Laminae (Sensory Integration)**
Laminae I to VI collectively form the dorsal horn and are primarily sensory in function. 

*   **Lamina I (Marginal Zone)**
    *   Receives input primarily from small nociceptive Aδ fibers and Sensation Of Pain, Itch And Temperature.
    *   Responds primarily to noxious (painful) stimuli.
    *   Projects axons to the lateral cervical nucleus, dorsal column nuclei, and [[thalamus]].
*   **Lamina II & Lamina III ([[Substantia Gelatinosa]])**
    *   Receives predominantly C fiber inputs.
    *   Processes nociceptive (pain) and strong mechanical stimuli.
    *   Axons primarily terminate locally, while a few project to other segments of the spinal cord.
*   **Lamina V**
    *   Serves as a major relay for the [[paleospinothalamic pathway]] (slow-chronic pain).
    *   Receives inputs after they pass through short-fiber neurons in the substantia gelatinosa.
    *   Gives rise to long axons that cross the [[anterior commissure]] to the opposite side of the cord, ascending via the anterolateral pathway to the brain.

#### **Ventral Horn Laminae (Motor Control)**
The ventral laminae accommodate efferent (motor) fibers and are primarily concerned with execution and modulation of motor control.

*   **Lamina VII & Lamina VIII**
    *   Contribute significantly to the motor laminae but are composed mainly of interneurons.
*   **Lamina IX**
    *   The primary motor lamina.
    *   Houses the large motor neurons whose axons exit via the ventral roots to innervate skeletal muscle.

#### **Central Zone**
*   **Lamina X**
    *   Functions as the intercommissural lamina, located around the central canal of the spinal cord.

> [!warning] Diagram Alert
> Cross section of the spinal cord showing the gray matter divided into Rexed laminae I through X

---

### **Descending Tract Terminations in Rexed Laminae**
Different descending pathways from the brain terminate preferentially on specific laminae to modulate sensory and motor activities:

| Descending Tract | Target Laminae |
| :--- | :--- |
| **Corticospinal tract** | III, IV, V, VI |
| **Raphespinal tract** | I, II, V, VI, VII |
| **[[Medullary reticulospinal tract]]** | I, II, V, VI, VII |
| **[[Pontine reticulospinal tract]]** | V, VII, VIII |

---

*💡 **Mnemonic for Remembering Laminae Functions:***  
**"Sensory Six, Motor Nine, Ten is on the middle line."**  
*(Laminae I-VI are sensory/dorsal, Lamina IX is the main motor/ventral, Lamina X is the intercommissural line in the middle)*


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
