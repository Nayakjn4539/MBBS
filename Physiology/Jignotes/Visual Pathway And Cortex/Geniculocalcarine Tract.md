---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1425
---


# Geniculocalcarine Tract (Visual Radiations)

The Geniculocalcarine Tract, also known as the Visual Radiations, is a critical neural pathway within the Visual System. It serves as the final relay for visual information traveling from the thalamus to the cerebral cortex for visual processing.

### Anatomical Pathway and Origin
The Visual Radiations consist of nerve fibers that arise from the Lateral Geniculate Nucleus (LGN) of the thalamus. These fibers project posteriorly through the brain to terminate in the [[Primary Visual Cortex]] located in the Occipital Lobe, specifically wrapping around the Calcarine Fissure. 

> [!warning] Diagram Alert
> representation of the visual field projections from the retina through the geniculocalcarine tract to the calcarine fissure in the occipital cortex

### Topographical Organization
The projection of these fibers from the Lateral Geniculate Nucleus to the Occipital Cortex maintains a highly organized, point-to-point Retinotopic Map. This spatial organization dictates exactly where different regions of the visual field are perceived in the brain:

*   **Hemispheric Crossing:** The left visual field is relayed via the Geniculocalcarine Tract to the Primary Visual Cortex of the right hemisphere, and vice versa.
*   **Medial versus Lateral Fibers:**
    *   Fibers originating from the medial half of the Lateral Geniculate Nucleus project to and terminate on the superior lip of the Calcarine Fissure.
    *   Fibers originating from the lateral half of the Lateral Geniculate Nucleus project to and terminate on the inferior lip of the Calcarine Fissure.
*   **Macular Representation:** The fibers responsible for relaying Macular Vision (central high-acuity vision) separate from the fibers carrying peripheral vision. The macular fibers terminate much more posteriorly on the lips of the Calcarine Fissure compared to the peripheral fibers. Because the representation of visual space correlates proportionally to the number of Afferent Axons that possess receptive fields in that area, the cortical area devoted to Macular Representation near the occipital pole is significantly larger than the area devoted to the rest of the visual field.

### Visual Field Projections to the Cortex
The way the upper and lower halves of the visual world project onto the anatomy of the Occipital Lobe is inverted:

| Visual Field Origin | Corresponding Cortical Gyrus | Anatomical Position relative to Calcarine Fissure | Source in LGN |
| :--- | :--- | :--- | :--- |
| **Lower half of visual field** | Cuneus Gyrus | Superior lip (above the sulcus) | Medial half of LGN |
| **Upper half of visual field** | Lingual Gyrus | Inferior lip (below the sulcus) | Lateral half of LGN |

*Table: Summary of Retinotopic Projections via the Geniculocalcarine Tract*.

> *Mnemonic:* **LU-UL** (Lower to Upper, Upper to Lower). 
> The **L**ower visual field projects to the **U**pper lip (Cuneus Gyrus).
> The **U**pper visual field projects to the **L**ower lip (Lingual Gyrus).
> Alternatively, remember **"L-L"**: **L**ower lip = **L**ingual gyrus.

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
