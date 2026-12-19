---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 546
---

# Sacral Hiatus

### Location and Boundaries
The **sacral hiatus** is an opening situated at the inferior aspect of the posterior (dorsal) surface of the [[Sacrum]]. It represents the inferior termination of the [[Sacral canal]] and is formed due to the failure of the laminae of the fifth sacral vertebra (and sometimes the fourth) to meet and fuse in the midline.

*   **Lateral Boundaries:** It is flanked on either side by the raised and palpable **sacral cornua** (inferior articular processes of the fifth sacral vertebra).
*   **Inferior Boundary:** The hiatus sits directly superior to the tip of the coccyx at a mean distance of 5.8 ± 0.9 cm.

> [!warning] Diagram Alert
> posterior view of the sacrum highlighting the sacral hiatus, the flanking sacral cornua, and the inverted equilateral triangle formed with the posterior superior iliac spines

### Surface Anatomy and Palpation
Accurate surface marking of the sacral hiatus is a critical clinical skill, primarily for accessing the epidural space. 

*   **The Inverted Triangle Landmark:** In adults, the sacral hiatus can be reliably located at the inferior apex of an **inverted equilateral triangle**. The base of this imaginary triangle is formed by a horizontal line connecting the left and right **posterior superior iliac spines**.
*   **Pediatric Variations:** This triangular landmark is *unreliable* in neonates and young infants. In this age group, surface identification via palpation is only possible once the sacral cornua have sufficiently developed.

### Clinical Anatomy: Caudal Epidural Block
The sacral hiatus provides a direct route into the epidural space for the administration of a Caudal epidural anaesthetic block, widely used in obstetrics and perineal surgeries.

**Procedural Anatomy:**
1.  The patient is positioned (usually lateral or prone), and the hiatus is palpated between the two sacral cornua, equidistant from the right and left posterior superior iliac spines.
2.  The needle is advanced through the skin and subcutaneous tissue.
3.  The needle then pierces the Posterior sacrococcygeal ligament to enter the sacral canal. 

**Safety Margins and the Dural Sac:**
When advancing the needle, the physician must be aware of the exact distance to the termination of the Dural sac to avoid an accidental dural puncture (spinal tap). 

| Anatomical Landmark | Distance / Level | Clinical Significance |
| :--- | :--- | :--- |
| **Termination of Dural Sac** | Usually ends at the level of the **S2 vertebra**. | Defines the lower limit of the subarachnoid space containing cerebrospinal fluid. |
| **Apex of Sacral Hiatus to Dural Sac** | Variable; mean distance ranges from **3.2 ± 1.2 cm to 4.5 ± 1.2 cm**. | Represents the safe maximum depth a needle can be advanced cranially within the sacral canal. |

*Mnemonic for Caudal Block Landmarks:*
To find the hiatus, remember the **3 P's of the Pelvic Triangle**:
**P**osterior superior iliac spine (Left)
**P**osterior superior iliac spine (Right)
**P**alpable sacral cornua (pointing to the hiatus at the apex)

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
