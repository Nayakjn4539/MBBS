---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 754
---

# Arcuate Pubic Ligament

### Arcuate Pubic Ligament (Inferior Pubic Ligament)

The arcuate pubic ligament (also known as the inferior pubic ligament) is a thick, arching band of fibrous tissue that rounds off the apex of the pubic arch. It is a critical stabilizing structure of the pelvis and a major anatomical landmark of the anterior [[perineum]].

#### Attachments and Extent
*   **Superior Attachment:** Blends intimately with the inferior aspect of the interpubic disc of the [[pubic symphysis]].
*   **Lateral Attachments:** Extends bilaterally to attach to the inferior pubic rami, connecting the lower borders of the symphyseal pubic surfaces. 
*   **Inferior Edge:** Hangs free, creating the rounded apex of the subpubic angle/pubic arch.

#### Anatomical Relations and Boundaries
*   **Deep Boundary of the Perineum:** The arcuate pubic ligament forms the absolute anterior boundary of the deep perineum (specifically at the apex of the urogenital triangle). 
*   **Relation to the Perineal Membrane:** The anterior border (apex) of the [[perineal membrane]] is attached to the pubic arch just below the arcuate pubic ligament. The attachment of the perineal membrane here is highly thickened and is referred to as the *transverse perineal ligament*.
*   **The Sub-pubic Gap:** A distinct anatomical opening exists between the concave inferior edge of the arcuate pubic ligament and the anterior border of the perineal membrane.

> [!warning] Diagram Alert
> Anterior view of the pubic arch showing the arcuate pubic ligament, the sub-pubic gap, the perineal membrane, and the passage of the deep dorsal vein

#### Structures Passing Beneath the Ligament
The sub-pubic gap created between the arcuate pubic ligament and the perineal membrane serves as an important neurovascular gateway from the perineum into the pelvis. 
*   **In Males:** Transmits the deep dorsal vein of the penis, which routes blood back to the prostatic venous plexus.
*   **In Females:** Transmits the deep dorsal vein of the clitoris, routing blood to the vesical venous plexus.

#### Functional and Clinical Significance
*   **Joint Stability:** Acts as a primary mechanical tie-beam that prevents the separation of the pubic bones under weight-bearing stress, stabilizing the secondary cartilaginous joint of the pubic symphysis.
*   **Protection of Vasculature:** The tough fibrous arch provides a bony-fibrous shield over the deep dorsal vein, preventing its compression against the pubic bone during sexual intercourse or minor pelvic trauma.
*   **Obstetric Landmark:** The angle and width of the pubic arch (rounded off by this ligament) are crucial dimensions evaluated during pelvimetry to determine the feasibility of vaginal delivery. 

### Summary of Anatomical Relations

| Structure/Direction | Relation to Arcuate Pubic Ligament |
| :--- | :--- |
| **Superiorly** | Interpubic disc of the pubic symphysis |
| **Inferiorly** | Sub-pubic gap and the anterior border of the perineal membrane |
| **Laterally** | Inferior pubic rami (ischiopubic rami) |
| **Posteriorly** | Retropubic space (of Retzius) and pelvic cavity |

**Mnemonic to remember the structures passing under the ligament:**
**A**lways **P**rotect **D**eep **D**orsals
(**A**rcuate **P**ubic ligament protects the **D**eep **D**orsal vein of the penis/clitoris).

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
