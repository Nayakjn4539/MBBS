---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 698
---

# Perineal Body

### Definition and Location
The perineal body, also known as the *central point of the perineum* or the *central tendon of the perineum*, is an essential fibromuscular node that anchors the pelvic floor. 
*   **General Location**: It is situated in the median plane, approximately 1.25 cm anterior to the anal margin.
*   **In Males**: It lies close to the bulb of the penis and is continuous anteriorly with the median raphe of the scrotum.
*   **In Females**: It lies directly posterior to the vaginal orifice and is attached to the posterior commissure of the labia majora. It acts as a critical physical barrier separating the lower one-fourth of the posterior vaginal wall from the anal canal.

> [!warning] Diagram Alert
> Diagram showing the diamond-shaped perineum from an inferior view, highlighting the central perineal body and the ten converging muscles forming a star-like inter-lacing network

### Muscles Attached to the Perineal Body
A total of **ten muscles** (two unpaired and four paired) converge and interlace at the perineal body, making it a critical junctional hub for pelvic floor integrity.

| Muscle Category | Name of the Muscle | Description / Quantity |
| :--- | :--- | :--- |
| **Unpaired Muscles** | [[External anal sphincter]] | Encircles the anal canal; anterior fibers blend into the node. |
| | Longitudinal muscle coat of anal canal | Smooth muscle fibers extending downward to interlace centrally. |
| **Paired Muscles** | Bulbospongiosus | Covers the bulb of the penis/vestibule; meets its counterpart at the median raphe and perineal body. |
| | Levator ani | Major pelvic diaphragm muscle; medial fibers (pubovaginalis/puboprostaticus) attach here. |
| | Superficial transversus perinei | Narrow muscle slips running transversely across the superficial perineal space. |
| | Deep transversus perinei | Transversely oriented muscle fibers in the deep perineal space. |

> **Mnemonic for the muscles of the Perineal Body:** 
> **"B-L-E-D-S"** 
> *   **B**ulbospongiosus (paired)
> *   **L**evator ani (paired) / **L**ongitudinal muscle of the anal canal (unpaired)
> *   External anal sphincter (unpaired)
> *   **D**eep transversus perinei (paired)
> *   **S**uperficial transversus perinei (paired)

### Functions
*   **Architectural Anchor**: Acts as the central keystone for the perineum and pelvic diaphragm, maintaining the mechanical stability of the urogenital and anal triangles.
*   **Pelvic Support**: Serves as one of the chief supports for the pelvic viscera, preventing them from herniating downward through the urogenital hiatus.

### Clinical Anatomy
*   **Obstetric Lacerations**: The perineal body is highly susceptible to spontaneous tearing during vaginal childbirth. These lacerations often extend posteriorly and can severely injure the anterior fibers of the external anal sphincter, compromising fecal continence.
*   **[[Episiotomy]]**: To prevent uncontrolled tearing of the perineal body during delivery, obstetricians may perform an episiotomy (deliberate surgical incision of the perineum). The incision is frequently directed mediolaterally (angled laterally) to purposefully avoid the midline structures, thereby sparing the perineal body and anal sphincters from traumatic disruption.
*   **Pelvic Organ Prolapse**: Because the perineal body is a primary pillar of pelvic support, severe stretching or tearing that is not satisfactorily repaired can compromise the pelvic floor. The subsequent widening of the urogenital hiatus commonly leads to [[uterine prolapse]], vaginal prolapse (cystocele/rectocele), or descent of other pelvic organs.
*   **Radiological Landmark**: In clinical imaging, the perineal body is frequently utilized to position radiological markers when assessing pelvic diaphragm dysfunction or structural prolapse.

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
