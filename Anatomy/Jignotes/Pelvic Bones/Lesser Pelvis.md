---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 675
---

# Lesser Pelvis

### Lesser Pelvis (True Pelvis)

The lesser pelvis is a rigid, bowl-shaped skeletal basin that continues inferiorly from the greater (false) pelvis. It constitutes the structural framework that houses and protects the distal urinary, digestive, and internal reproductive tracts, while also serving as the bony birth canal in females. 

#### Boundaries and Extent
The lesser pelvis is defined by two major anatomical apertures and a central cavity:
*   **Pelvic inlet (Superior Aperture):** This forms the superior boundary that separates the lesser pelvis from the greater pelvis above it. It is bounded posteriorly by the sacral promontory, laterally by the arcuate line of the ilium, and anteriorly by the pecten pubis and pubic crest. Together, these bony landmarks form the *linea terminalis*. 
*   **Pelvic Outlet (Inferior Aperture):** This forms the inferior boundary, which is closed in life by the soft tissues of the pelvic floor. It is diamond-shaped and bounded by the [[Pubic symphysis]] anteriorly, the ischiopubic rami and ischial tuberosities anterolaterally, the sacrotuberous ligaments posterolaterally, and the tip of the coccyx posteriorly.

> [!warning] Diagram Alert
> sagittal section of the lesser pelvis showing the planes of the inlet and outlet and the J-shaped axis of the pelvic cavity

#### Angles and Axis of the Pelvic Cavity
The pelvic cavity is a short, curved canal with a significantly longer posterior wall compared to its anterior wall. 
*   **Plane of the Inlet:** Lies at an angle of 50° to 60° to the horizontal plane when the body is in the anatomical position.
*   **Plane of the Outlet:** Lies at an angle of approximately 15° to the horizontal plane.
*   **Axis of the Pelvic Cavity:** Because of the curve of the sacrum and the discrepancy in wall lengths, the axis of the cavity is distinctly **J-shaped**; it directs downwards and backwards initially, and then swings downwards and forwards.

#### Walls of the Lesser Pelvis
The walls of the true pelvis are formed by an intricate ring of bones, membranes, and ligaments. 

| Wall | Anatomical Composition | Key Features |
| :--- | :--- | :--- |
| **Anterior Wall** | Bodies of the pubic bones, pubic rami, and the pubic symphysis. | This is the shallowest wall of the pelvis, measuring only about 5 cm in depth. |
| **Posterior Wall** | Sacrum and coccyx. | Concave and much longer (measuring about 15 cm); features 5 pairs of anterior sacral foramina for exiting nerves. |
| **Lateral Wall** | Lower part of the ilium, the ischium, the obturator membrane, and the sacrotuberous and sacrospinous ligaments. | Contains the [[Obturator foramen]] and forms the greater and lesser sciatic foramina. |

#### Muscles of the Lesser Pelvis
The musculature of the lesser pelvis is functionally divided into two distinct groups based on whether they line the lateral walls or form the floor:
1.  **Muscles of the Lateral Wall:** The *obturator internus* and *piriformis* muscles pad the lateral bony walls before exiting the pelvis to act as short lateral rotators of the hip joint.
2.  **Muscles of the Pelvic Floor:** The *levator ani* and *coccygeus* muscles of both sides unite to form the [[Pelvic diaphragm]]. This diaphragm acts as a dynamic muscular sling that seals the pelvic outlet and supports the pelvic viscera.

#### Associated Ligaments and Foramina
The ligaments of the lesser pelvis are crucial for converting bony notches into functional passageways:
*   **Obturator Membrane:** A strong fibrous sheet that covers the majority of the obturator foramen, leaving only a small superior gap (obturator canal) for the passage of the obturator nerve and vessels.
*   **Sacrotuberous and Sacrospinous Ligaments:** These robust ligaments bridge the gap between the hip bone and the sacrum. They convert the greater and lesser sciatic notches into the greater and lesser sciatic foramina, which act as principal gateways for neurovascular bundles and muscles exiting the pelvis to enter the gluteal region or perineum.

#### Clinical Anatomy
*   **Pelvic Prolapse:** The pelvic floor muscles must withstand raised intra-abdominal pressure. Injury to the pelvic floor (frequently occurring during difficult vaginal deliveries) can lead to the downward prolapse of the uterus, vagina, or rectum.
*   **Caudal Anaesthesia:** The sacral hiatus provides access to the sacral canal, allowing anaesthetic agents to bathe the 2nd to 4th sacral nerves and the coccygeal nerve, a technique widely used for painless childbirth. 
*   **Referred Pain:** Inflammatory conditions within the lesser pelvis, such as an inflamed pelvic appendix or ovarian disease, can irritate the adjacent obturator nerve. This often presents clinically as referred pain along the medial aspect of the thigh.

***

**Mnemonic to Remember Structures Crossing the Pelvic Brim (Over the Ala of the Sacrum):**
From lateral to medial, remember **OILS**:
*   **O**bturator nerve
*   **I**liolumbar artery
*   **L**umbosacral trunk
*   **S**ympathetic chain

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
