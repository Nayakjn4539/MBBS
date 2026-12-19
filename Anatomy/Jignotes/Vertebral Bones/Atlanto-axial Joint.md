---
status: pending
tags: []
subject: Anatomy
topic: Vertebral Bones
up: 1070
---
# Atlanto-axial Joint

### Overview of the Atlanto-axial Joint

The atlanto-axial joint is a complex articulation that connects the first cervical vertebra (atlas) to the second cervical vertebra (axis). This structural arrangement functions as a highly specialized unit that facilitates the rotation of the head while maintaining stability to protect the delicate neural structures running through the vertebral canal.

It is composed of **three** distinct synovial joints:
1.  One **Median atlanto-axial joint**
2.  Two **Lateral atlanto-axial joints**

> [!warning] Diagram Alert
> median and lateral atlanto-axial joints showing the dens, anterior arch of atlas, and cruciform ligament

### Articulations and Joint Types

The articulation relies heavily on the bony peg of the axis, known as the dens of axis, which projects superiorly to articulate with the atlas. 

| Joint | Type of Synovial Joint | Articulating Surfaces |
| :--- | :--- | :--- |
| **Lateral Atlanto-axial Joints** (Paired) | Plane / Gliding joint | Formed between the inferior articular facets of the lateral masses of the atlas and the superior articular facets of the axis. |
| **Median Atlanto-axial Joint** (Unpaired) | Pivot joint | Formed between the anterior surface of the dens and the oval facet on the posterior surface of the anterior arch of the atlas. |

*Note on the Median Joint Cavity:* The median joint actually possesses two separate synovial cavities. The anterior cavity is situated between the posterior surface of the anterior arch of the atlas and the dens, surrounded by a loose capsular ligament. The posterior cavity, which is larger, sits between the dens and the transverse ligament.

### Ligaments Supporting the Joint

The ligaments of the atlanto-axial region are exceptionally strong to provide stability, compensating for the lack of a traditional interlocking vertebral body and intervertebral disc.

*   **transverse ligament of atlas:** A broad and robust band that arches across the atlantal ring directly behind the dens. It divides the ring of the atlas into two unequal compartments, with the anterior third securely containing the dens. This ligament is the primary stabilizer retaining the dens in its position.
*   **cruciform ligament:** The transverse ligament is covered anteriorly by a thin layer of articular cartilage. From its upper margin, a strong superior longitudinal band arises and inserts into the basilar part of the occipital bone. From its inferior surface, a weaker inferior longitudinal band passes to the posterior surface of the axis. Together, the transverse and longitudinal components form the cross-shaped cruciform ligament.
*   **Apical ligament:** A midline structure that runs from the tip of the dens to the foramen magnum, recognized embryologically as a remnant of the notochord.

### Movements

The primary movement permitted at the atlanto-axial joint is the horizontal rotation of the head. 
*   **The "No" Movement:** The pivot nature of the median joint allows the skull and atlas to rotate as a single unit around the dens, corresponding to the side-to-side movement of shaking the head to indicate "No".

### Anatomical Relations

*   **Posteriorly:** The most critical 'at risk' structure is the [[spinal cord]], which lies immediately posterior to the median atlanto-axial joint and the transverse ligament.
*   **Anteriorly:** The joints and their capsular ligaments are separated from the buccopharyngeal fascia and the superior pharyngeal constrictor muscle by the longus capitis, the longus colli, and the prevertebral fascia.

### Clinical Anatomy

**1. Judicial Hanging and Hangman's Injury**
In cases of execution by hanging or severe high-velocity trauma, extreme hyperextension forces cause a sudden and violent posterior dislocation. 
*   *Pathology:* The transverse ligament of atlas ruptures, freeing the dens. 
*   *Consequence:* The freed dens is violently thrust backward into the vertebral canal, crushing the lowest part of the [[medulla oblongata]] where the vital vasomotor and respiratory centers are located, leading to instantaneous death.

**2. Rheumatoid Arthritis (RA)**
The atlanto-axial joint is a common target for chronic inflammatory changes in RA.
*   *Pathology:* Persistent inflammation can cause the formation of a pathological soft tissue mass known as a *pannus*. 
*   *Consequence:* Bone erosion and ligamentous laxity can result in craniocervical instability. The expanding pannus may encroach upon the vertebral canal, resulting in severe spinal cord compromise and neurologic deficits. 

> **Mnemonic to Remember the Median Joint Action:**
> *When the examiner asks if your neck is broken, your Atlanto-Axial joint says **"NO"** (rotates).* 
> *(Just make sure the **Transverse Ligament** isn't torn, or the **Dens** will crush your Medulla!)*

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
