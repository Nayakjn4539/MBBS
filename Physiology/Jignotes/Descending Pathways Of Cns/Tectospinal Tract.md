---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1264
---

# Tectospinal Tract

**Classification**
The tectospinal tract is a descending motor pathway classified under the [[Descending Pathways#Medial System Pathways|medial system pathways]] of the [[central nervous system]]. 

**Origin**
* Originates from the deep layers of the superior colliculus (also known as the tectum), which is located in the midbrain.

**Course and Decussation**
* **Decussation:** Immediately after originating from the superior colliculus, the fibers cross over to the opposite side (contralateral side), passing just below the periaqueductal gray.
  * *Important Exception:* While almost all other medial descending pathways descend ipsilaterally in the brain and spinal cord, the tectospinal tract is the unique exception because it completely crosses over to the opposite side.
* **Descent:** After crossing, the fibers descend through the brainstem and enter the spinal cord, traveling downward within the ventral funiculus (anterior column). 
* **Size & Extent:** It is the smallest of all the descending tracts and is a short pathway, extending only as far down as the midcervical region of the spinal cord.

> [!warning] Diagram Alert
> A schematic pathway tracing the Tectospinal Tract originating from the superior colliculus in the midbrain, decussating below the periaqueductal gray, and descending through the brainstem into the ventral funiculus of the cervical spinal cord, terminating on medial ventral horn motor neurons.

**Termination**
* The tract terminates exclusively in the cervical spinal cord.
* The fibers synapse on the medial group of interneurons and motor neurons located in the ventral horn.

**Function**
* **Postural Control:** Because it terminates on the medial group of motor neurons, it is primarily involved in the regulation of posture and the control of axial muscles and proximal limb muscles.
* *Mnemonic:* **T**ecto**S**pinal **T**ract helps you **T**urn your **S**kull **T**oward **T**hreats. (Since it originates in the superior colliculus—the visual reflex center—and stops at the cervical level, it coordinates reflex neck movements to orient the head toward visual or auditory stimuli).

**Summary Table: Key Features of the Tectospinal Tract**

| Feature | Description |
| :--- | :--- |
| **Pathway Type** | Medial system pathway (Descending) |
| **Origin** | Deep layers of the superior colliculus (tectum) |
| **Decussation** | Contralateral (crosses below the periaqueductal gray) |
| **Spinal Location** | Ventral funiculus |
| **Termination** | Midcervical region (synapses on medial interneurons and motor neurons) |
| **Primary Function** | Regulation of posture and control of axial muscles |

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
