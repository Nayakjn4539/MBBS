---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 592
---

# Right Anterior Intraperitoneal Space

**Synonym:** Right Subphrenic Space

The right anterior intraperitoneal space is a major subdivision of the supracolic compartment of the peritoneal cavity. It is a potential space situated immediately below the diaphragm and represents a highly clinically significant site for the accumulation of pathological fluids.

#### Boundaries and Anatomical Relations
*   **Superior and Anterior:** Formed by the inferior surface of the Respiratory diaphragm.
*   **Inferior and Posterior:** Formed by the anterior, superior, and right lateral surfaces of the right lobe of the [[liver]].
*   **Left (Medial) Boundary:** Separated from the left subphrenic space by the falciform ligament.
*   **Posterior Boundary:** Bounded posteriorly by the superior layer of the coronary ligament and the right triangular ligament.

#### Communications
*   **Inferiorly:** It communicates freely with the right paracolic gutter.

#### Clinical Anatomy
*   **Subphrenic Abscess:** The right anterior intraperitoneal space is a frequent site for the localization of pus or fluid, leading to a condition known as a subphrenic abscess.
*   **Gravitational Fluid Accumulation:** Because the right paracolic gutter is deeper and wider than the left paracolic gutter, infected fluid from the lower abdomen and right iliac fossa preferentially ascends into the right subphrenic space when a patient is lying in a supine position. This anatomical fact explains why right-sided subphrenic collections are significantly more common than left-sided ones.

**Table: Common Sources of Infection Spreading to the Right Subphrenic Space**

| Source of Infection | Mechanism / Pathway of Spread |
| :--- | :--- |
| **vermiform appendix** (Appendicitis) | Purulent fluid ascends from the right iliac fossa via the deep right paracolic gutter when the patient is supine. |
| **gallbladder** (Cholecystitis) | Direct local spread from biliary inflammation, perforation, or empyema. |
| **Upper Abdominal Surgery** | Accumulation of infected fluid, blood, or bile following operative procedures. |

> [!warning] Diagram Alert
> sagittal and coronal cross-sections of the abdomen demonstrating the boundaries of the right subphrenic space between the diaphragm and the right lobe of the liver, highlighting the falciform ligament, superior coronary ligament, and the connecting right paracolic gutter

**Mnemonic to Remember Boundaries and Spread:**
**F**luid **C**an **P**ool **R**ight **A**bove **L**iver!
*   **F**alciform ligament (Left/Medial boundary)
*   **C**oronary ligament (Posterior boundary)
*   **P**aracolic gutter (Inferior communication for ascending infection)
*   **R**espiratory diaphragm (**A**bove / Superior boundary)
*   **L**iver (Below / Inferior boundary)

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
