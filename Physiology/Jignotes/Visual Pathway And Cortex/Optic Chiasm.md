---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1422
---

# Optic Chiasm

### Optic Chiasm: Structure and Function

The **optic chiasm** is a critical, X-shaped structure within the **[[visual pathway]]** located at the base of the brain, just above the **[[pituitary gland]]**. It serves as the point where the **optic nerves** from both eyes converge and a partial crossing (decussation) of nerve fibers occurs.

#### Fiber Decussation (Crossing)
The unique arrangement of fiber crossing at the optic chiasm ensures that visual information from the same half of the visual field in both eyes is processed by the contralateral hemisphere of the brain.
*   **Nasal Retinal Fibers**: Axons originating from the **ganglion cells** in the nasal (medial) half of each retina cross the midline at the optic chiasm to join the contralateral **[[optic tract]]**. Because the optical system of the eye inverts and reverses the image, these nasal retinal fibers carry visual information from the **temporal visual fields** (outer visual fields).
*   **Temporal Retinal Fibers**: Axons originating from the temporal (lateral) half of each retina do *not* cross at the optic chiasm. They continue posteriorly into the ipsilateral **optic tract**. These fibers carry visual information from the **nasal visual fields** (inner visual fields).

> [!warning] Diagram Alert
> diagram showing the optic nerves from both eyes meeting at the optic chiasm, with nasal retinal fibers crossing to the opposite side and temporal retinal fibers staying on the same side, continuing into the optic tracts

#### Pathway Progression
After passing through the **optic chiasm**, the reorganized bundles of nerve fibers form the left and right **optic tracts**. 
*   The **right optic tract** contains fibers from the temporal half of the right retina and the nasal half of the left retina, thus carrying information entirely from the **left visual field**.
*   The **left optic tract** contains fibers from the temporal half of the left retina and the nasal half of the right retina, carrying information entirely from the **right visual field**.

These tracts then primarily project to the **lateral geniculate nucleus** (LGN) of the **[[thalamus]]**, before traveling via the **visual radiations** to the **[[primary visual cortex]]** (**striate cortex**) in the **occipital lobe**.

### Clinical Significance: Visual Field Defects

Lesions affecting the **visual pathway** produce characteristic visual field defects depending on their exact location. Because of its central position, damage to the **optic chiasm** produces a highly specific and localizing clinical sign.

#### Bitemporal Hemianopsia
Interruption of the crossing fibers within the **optic chiasm** results in a condition known as **[[Optic Chiasm#Bitemporal Hemianopsia|bitemporal hemianopsia]]** (or bitemporal hemianopia).
*   **Pathophysiology**: A lesion exactly at the center of the chiasm destroys the decussating **nasal retinal fibers** from both eyes. 
*   **Visual Defect**: Because the nasal retina is responsible for perceiving the temporal portion of the visual field, the patient experiences a loss of vision in the outer (temporal) halves of both visual fields.
*   **Common Causes**: Due to the close anatomical relationship between the **optic chiasm** and the **sella turcica**, this type of lesion is most frequently caused by the upward growth of a **pituitary tumor** (e.g., **[[pituitary adenoma]]**) that compresses the chiasm.

| Lesion Location | Affected Fibers | Resulting Visual Field Defect |
| :--- | :--- | :--- |
| **[[Optic Nerve]]** (Unilateral) | All fibers from one eye | Unilateral blindness (**[[scotoma]]** or total loss) in that eye |
| **Optic Chiasm** (Central) | Crossing **nasal retinal fibers** | **Bitemporal hemianopsia** |
| **Optic Tract** (Unilateral) | Ipsilateral temporal fibers & Contralateral nasal fibers | **Homonymous hemianopsia** (loss of contralateral visual field) |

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
