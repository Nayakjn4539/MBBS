---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1104
---

# Suboccipital Triangle

The suboccipital triangle is a deep muscular space situated in the suboccipital region of the neck, between the occipital bone of the skull and the posterior aspect of the Axis (C2 vertebra).

### Boundaries
The triangle is bounded by three of the four suboccipital muscles:
*   **Superomedial boundary:** Rectus capitis posterior major muscle (supplemented medially by the rectus capitis posterior minor muscle).
*   **Superolateral boundary:** Obliquus capitis superior muscle.
*   **Inferolateral (Inferior) boundary:** Obliquus capitis inferior muscle.

### Roof
The roof covering the suboccipital triangle is formed by:
*   **Medial aspect:** Dense fibrous tissue covered by the *semispinalis capitis* muscle.
*   **Lateral aspect:** *Longissimus capitis* muscle (and occasionally the *splenius capitis* muscle).

### Floor
The floor of the triangle is formed by the deepest bony and membranous structures in this region:
1.  **Posterior arch of the Atlas (C1 vertebra)**.
2.  **Posterior atlanto-occipital membrane**.

### Contents
The structures contained within the suboccipital triangle are:
1.  **Third part of the [[Vertebral artery]]:** It appears at the foramen transversarium of the atlas, grooves the posterior arch of the atlas, and leaves the triangle by passing deep to the lateral edge of the posterior atlanto-occipital membrane.
2.  **Dorsal ramus of C1 (the Suboccipital nerve):** Emerges between the posterior arch of the atlas and the vertebral artery to supply the suboccipital muscles.
3.  **Suboccipital plexus of veins:** A complex venous network that drains the muscular veins, occipital veins, internal vertebral venous plexus, and the condylar emissary vein.

> **Mnemonic for the Contents of the Suboccipital Triangle:**
> **V**ery **N**ervous **V**eins 
> * **V**ertebral artery (3rd part)
> * **N**erve C1 (Suboccipital nerve)
> * **V**enous plexus (Suboccipital plexus of veins)

> [!warning] Diagram Alert
> Boundaries, floor, and contents of the suboccipital triangle showing the vertebral artery grooving the atlas

### Muscles of the Suboccipital Region
There are four suboccipital muscles. Three of these form the direct boundaries of the suboccipital triangle. All four are supplied by the dorsal ramus of C1 (suboccipital nerve).

| Muscle | Origin | Insertion | Action |
| :--- | :--- | :--- | :--- |
| **Rectus capitis posterior major** | Spine of the axis (C2) | Lateral part of the inferior nuchal line of the occipital bone | Extension and ipsilateral rotation of the head |
| **Rectus capitis posterior minor** | Posterior tubercle of the atlas (C1) | Medial part of the inferior nuchal line of the occipital bone | Extension of the head |
| **Obliquus capitis superior** | Transverse process of the atlas (C1) | Occipital bone (between the superior and inferior nuchal lines) | Extension and lateral flexion of the head |
| **Obliquus capitis inferior** | Spine of the axis (C2) | Transverse process of the atlas (C1) | Ipsilateral rotation of the atlas and head |

### Clinical Anatomy
*   **Cisternal Puncture:** When a lumbar puncture fails or is contraindicated, cerebrospinal fluid (CSF) can be obtained via a cisternal puncture. The needle is introduced in the posterior midline above the spine of the axis, passing through the posterior atlanto-occipital membrane (which lies in the floor of the triangle) into the cerebellomedullary cistern (cisterna magna).
*   **Surgical Access:** The suboccipital triangle provides a landmark and a surgical corridor to safely isolate and access the third part of the vertebral artery.
*   **Suboccipital Venous Plexus:** Due to its extensive and complex connections (including the internal vertebral venous plexus and emissary veins), it can act as a potential route for the spread of infection from the neck to the intracranial dural venous sinuses.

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
