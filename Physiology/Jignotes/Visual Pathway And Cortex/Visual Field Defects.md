---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1432
---

# Visual Field Defects

### Visual Pathway and Cortical Lesions: Visual Field Defects

#### Basic Terminology of Visual Field Defects
*   **[[Scotoma]]**: A blind spot or localized area of vision loss in the **visual field**. A physiologic scotoma normally exists at the **[[optic disc]]** (the anatomical "blind spot" which lacks **photoreceptors**).
*   **Hemianopia** (or **Hemianopsia**): Loss of vision in one half of the **visual field**.
*   **Quadrantanopia** (or **Quadrantanopsia**): Loss of vision in one quarter of the **visual field**.
*   **Homonymous**: Affecting the same side of both visual fields (e.g., both right halves).
*   **Heteronymous**: Affecting opposite sides of the visual fields (e.g., both temporal halves).
*   **Macular Sparing**: Loss of peripheral vision with intact **macular vision** (central vision).

#### Anatomical Rules of the Visual Pathway
To understand visual field defects, the routing and crossing of nerve fibers must be mapped out:
1.  Fibers from the **nasal hemiretina** (which process the **temporal visual field**) *decussate* (cross) at the **[[optic chiasm]]**.
2.  Fibers from the **temporal hemiretina** (which process the **nasal visual field**) remain *uncrossed* and project ipsilaterally.
3.  Therefore, the **[[optic tract]]**, **lateral geniculate nucleus** (LGN), and **visual cortex** on one side process visual information entirely from the *contralateral* visual field.

> [!warning] Diagram Alert
> visual pathway showing lesions at optic nerve, optic chiasm, optic tract, and visual cortex with corresponding visual field defect maps

#### Specific Lesions and Corresponding Visual Field Defects

##### 1. Lesion of the Optic Nerve
*   **Pathology:** Complete interruption of one **[[optic nerve]]**.
*   **Defect:** Complete **monocular blindness** (total loss of vision in the ipsilateral eye). 
*   *Note:* A tiny localized lesion in the **[[retina]]** or optic nerve can cause a localized **scotoma**.

##### 2. Lesion of the Optic Chiasm
*   **Pathology:** Damage to the crossing fibers in the center of the **optic chiasm** (fibers originating from both nasal hemiretinas).
*   **Common Cause:** An expanding **pituitary tumor** protruding from the **sella turcica**.
*   **Defect:** **Bitemporal Hemianopia** (a type of **heteronymous hemianopia**).
*   **Mechanism:** Loss of fibers from the nasal retinas eliminates vision in both temporal visual fields, producing a "tunnel vision" effect.

##### 3. Lesion of the Optic Tract
*   **Pathology:** Complete interruption of the **optic tract** (which contains uncrossed temporal fibers of the ipsilateral eye and crossed nasal fibers of the contralateral eye).
*   **Defect:** Contralateral **Homonymous Hemianopia**.
*   **Example:** A lesion in the right optic tract causes left homonymous hemianopia (loss of the left visual field in both eyes).

##### 4. Lesions of the Geniculocalcarine Tract (Visual Radiation)
*   **Pathology:** Partial lesions of the projections from the **[[lateral geniculate body]]** to the **striate cortex**.
*   **Defect:** Contralateral **Homonymous Quadrantanopia**.
*   **Specific Tracts:**
    *   **Lingual Gyrus Projection (Lower Fibers):** Fibers from the lower retinal quadrants end on the inferior lip of the **calcarine fissure** (**lingual gyrus**). A lesion here causes a **Superior Homonymous Quadrantanopia** (upper visual field defect).
    *   **Cuneus Gyrus Projection (Upper Fibers):** Fibers from the upper retinal quadrants end on the superior lip of the **calcarine fissure** (**cuneus gyrus**). A lesion here causes an **Inferior Homonymous Quadrantanopia** (lower visual field defect).

> **Mnemonic for Cortical Projections & Field Defects:**
> * **L**ingual gyrus = **L**ower retina = **L**ooks up (Superior visual field defect; often remembered as *"Pie in the sky"*).
> * Conversely, Cuneus lesions produce inferior defects (*"Pie on the floor"*).

##### 5. Lesions of the Primary Visual Cortex (Occipital Lobe)
*   **Pathology:** Large lesions in the **occipital cortex** (such as from a **cerebral infarction** / stroke).
*   **Defect:** Contralateral **Homonymous Hemianopia** with **Macular Sparing**.
*   **Mechanism of Macular Sparing:** The cortical representation of the **[[macula]]** is anatomically separate and disproportionately large relative to the peripheral fields (spanning out toward the **occipital pole**). Therefore, occipital lesions must extend considerable distances to destroy both macular and peripheral vision simultaneously. 

#### Summary Table of Visual Field Defects

| Site of Lesion | Type of Visual Field Defect | Clinical Characteristics |
| :--- | :--- | :--- |
| **Retina** / Partial **Optic Nerve** | **Scotoma** | Localized blind spot in one eye. |
| Complete **Optic Nerve** | **Monocular Blindness** | Total loss of vision in the affected eye. |
| **Optic Chiasm** (Central) | **Bitemporal Hemianopia** | Loss of outer (temporal) visual fields in both eyes. |
| **Optic Tract** | Contralateral **Homonymous Hemianopia** | Loss of the same half of the visual field in both eyes. |
| **Visual Radiation** (Partial) | Contralateral **Homonymous Quadrantanopia** | Loss of one quarter of the visual field in both eyes. |
| **Visual Cortex** | Contralateral **Homonymous Hemianopia** with **Macular Sparing** | Loss of half of the visual field with intact central (macular) vision. |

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
