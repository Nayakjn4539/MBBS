---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 948
---
# Occipital Lobe

### Location and Boundaries
The occipital lobe forms the posterior pole of the cerebral hemisphere. 
*   **Anterior Boundary:** It occupies the small area located posterior to the parieto-occipital sulcus. 
*   **Inferior Boundary:** It rests upon the [[tentorium cerebelli]], which structurally separates the occipital lobes of the cerebrum from the underlying cerebellum. 

> [!warning] Diagram Alert
> medial and superolateral surfaces of the occipital lobe showing sulci, gyri, and functional areas

### Sulci and Gyri of the Occipital Lobe
The cerebral cortex of the occipital lobe is folded into specific gyri separated by sulci to increase the functional surface area.

**Superolateral Surface**
*   **Transverse occipital sulcus:** Separates the superior occipital gyrus from the arcus parieto-occipitalis.
*   **Lateral occipital sulcus:** Divides the lateral surface into superior and inferior occipital gyri.
*   **Lunate sulcus:** A vertically oriented sulcus that separates the occipital gyri from the occipital pole.
*   **Other features:** Includes the superior and inferior polar sulci, as well as the gyrus descendens.

**Medial Surface**
*   **Calcarine sulcus:** Begins near the occipital pole in two converging rami and runs forward to a point below the splenium of the corpus callosum. 
*   **Parieto-occipital sulcus:** Joins the calcarine sulcus at an acute angle.
*   **Cuneus:** A distinct wedge-shaped gyrus located between the parieto-occipital sulcus and the calcarine sulcus.
*   **Lingual gyrus:** Located below the calcarine sulcus.

### White Matter Connections
The white matter underlying the occipital cortex contains important association, commissural, and projection fibers:
*   **Forceps Major:** A large bundle of commissural fibers that extends from the splenium of the corpus callosum to connect the occipital lobes of the two hemispheres.
*   **Optic Radiation:** Projection fibers arising from the [[lateral geniculate body]] of the thalamus that course backward to terminate in the primary visual cortex.
*   **Vertical Occipital Tract of Wernicke:** A system of short and long association fibers connecting the superior, middle, and inferior occipital regions.

### Blood Supply
The occipital lobe and its pole are supplied primarily by the **posterior cerebral artery**. However, the extreme posterior tip (occipital pole) often receives a collateral blood supply from the terminal branches of the middle cerebral artery.

### Functional Areas of the Occipital Lobe
The occipital lobe is dedicated almost entirely to the processing of visual information. 

| Functional Area | Brodmann Area | Location | Major Afferents | Function | Effect of Lesion |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary Visual Area (Striate Area)** | Area 17 | Walls and lips of the calcarine sulcus and surrounding cuneus and lingual gyrus. | Optic radiation from the lateral geniculate body. | Visual perception of color, size, form, motion, and illumination. | Contralateral homonymous hemianopia (often with macular sparing). |
| **Secondary Visual Area (Visuopsychic / Parastriate & Peristriate Area)** | Areas 18, 19 | Surrounds the primary visual (striate) area. | Primary visual cortex (Area 17) and thalamus. | Correlation of visual impulses with past memory; recognition of objects seen; depth perception. | Visual agnosia (inability to recognize objects despite intact vision). |

*Note: The primary visual cortex is characterized histologically by the prominent Stria of Gennari, an external band of Baillarger that gives the cortex its "striate" appearance.*

### Clinical Anatomy
*   **Macular Sparing:** A unilateral thrombotic occlusion of the posterior cerebral artery typically causes a contralateral homonymous hemianopia. However, central (macular) vision is often preserved. This "macular sparing" occurs because the occipital pole, which represents the macula, receives a dual blood supply from both the posterior cerebral artery and collateral branches of the middle cerebral artery.
*   **Visual Agnosia:** Destruction of the secondary visual areas (18 and 19) results in visual agnosia. The patient can *see* an object (because Area 17 is intact) but cannot *recognize* or interpret what the object is based on past visual memory.

> **Mnemonic for Occipital Lobe Areas:**
> **17 SEES, 18 & 19 SORTS** 
> *   Area **17** **SEES** the raw image (primary visual perception).
> *   Areas **18 & 19** **SORTS** it out (associates, synthesizes, and recognizes the object).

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
