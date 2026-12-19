---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Bones
up: 542
---

# L5 Lumbar Vertebrae

# Fifth Lumbar Vertebra (L5)

The fifth lumbar vertebra is an atypical vertebra and the largest of all the lumbar vertebrae. It is structurally adapted to support the weight of the upper body and transmit it to the pelvic girdle. 

### Distinguishing Atypical Features
*   **transverse process:** They are thick, short, and pyramidal in shape. Their base is attached to the whole thickness of the pedicle and widely encroaches on the side of the vertebral body.
*   **Articular Processes:** The distance between the inferior articular processes is equal to or greater than the distance between the superior articular processes.
*   **Spinous Process:** The spine is small, short, and rounded at the tip.

### Other Morphological Features
*   **Vertebral Body:** It is the largest of all lumbar vertebrae. Its anterior surface is much more extensive and markedly deeper than the posterior surface. This significant difference in height contributes to the creation of the sharp **lumbosacral angle** (sacrovertebral angle).
*   **Pedicles:** They are directed backwards and laterally.
*   **Articular Facets:** The superior articular facets look more backwards than medially, and the inferior articular facets look more forwards than laterally when compared to typical lumbar vertebrae.

> [!warning] Diagram Alert
> superior and lateral views of the fifth lumbar vertebra showing its massive body and encroaching transverse processes

### Articulations and Stability
The L5 vertebra articulates inferiorly with the first sacral segment of the **[[sacrum]]** to form the lumbosacral joint. The stability of the L5 vertebra on the sacrum is increased by:
1.  **Widely spaced articular processes**.
2.  **iliolumbar ligament:** A strong ligament that extends from the stout transverse process of the L5 vertebra to the iliac crest. It fans out inferiorly to attach to the lateral part of the ala of the sacrum as the lumbosacral ligament.
3.  **Lumbosacral Angle:** The body of the fifth lumbar vertebra makes an angle of about 120° (opening backwards) with the sacrum.

### Comparison Table: Typical vs. Atypical (L5) Lumbar Vertebra

| Feature | Typical Lumbar (L1-L4) | Fifth Lumbar (L5) |
| :--- | :--- | :--- |
| **Vertebral Body** | Kidney-shaped, slightly deeper anteriorly | Largest, markedly deeper anteriorly |
| **Transverse Process** | Thin, tapering, attached to the junction of pedicle and lamina | Thick, short, pyramidal; base attaches to entire pedicle and encroaches on the body |
| **Spinous Process** | Quadrilateral, hatchet-shaped | Small, short, and rounded at the tip |
| **Articular Facets** | Inferior facets are closer together than superior facets | Distance between inferior facets is equal to or greater than superior facets |

### Clinical Anatomy
*   **Sacralization of L5:** A developmental segmentation anomaly where the fifth lumbar vertebra or its transverse process may be fused, on one or both sides, with the sacrum. Sometimes the transverse process may articulate with the ala of the sacrum or the ilium. This structural fusion can cause compression of the fifth lumbar nerve, leading to pain.
*   **Herniated Intervertebral Disc:** The L5-S1 intervertebral disc is a highly susceptible site for disc herniation due to the intense biomechanical stress at the lumbosacral junction. Posterolateral herniation here can narrow the intervertebral foramen, compressing the corresponding nerve root and causing shooting pain down the back of the leg.

### Mnemonic
To easily recall the unique characteristics of the L5 vertebra, use the mnemonic **MASS**:
*   **M**assive body (markedly deeper anteriorly)
*   **A**typical transverse processes (thick, pyramidal, encroaching on the body)
*   **S**hort, rounded spinous process
*   **S**paced inferior articular processes (distance is equal to or greater than the superior facets)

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
