---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 213
---

# Development of Nasolacrimal Duct

### Embryological Origin

The nasolacrimal duct and lacrimal sac originate from the surface ectoderm of the developing face. 

During the development of the face, a distinct groove called the naso-optic furrow (also referred to as the nasolacrimal furrow or nasomaxillary groove) forms. 

**Location of the Furrow:**
*   It is situated along the line of junction between the maxillary process and the lateral nasal process.
*   It extends from the medial angle of the eye down to the region of the developing mouth.

> [!warning] Diagram Alert
> cross section and anterior view of the developing face showing the fusion of the maxillary process and lateral nasal process along the naso-optic furrow

### Stages of Development

The transition from a superficial groove to a functional, canalized duct system occurs through a highly regulated sequence of events:

1. **Formation of the Solid Cord:** The ectoderm at the floor of the naso-optic furrow thickens to form a solid cord of cells known as the nasolacrimal ridge.
2. **Submergence:** This solid cord of ectodermal cells subsequently detaches from the surface and sinks deep into the underlying [[mesenchyme]].
3. **Canalization:** Between the 9th and 12th postmenstrual weeks, the buried solid cord undergoes a process of apoptosis and cellular reorganization to become canalized (develop a continuous central lumen).
4. **Regional Differentiation:** 
    *   **Upper Portion:** The superior, dilated aspect of this canalized cord differentiates to form the lacrimal sac.
    *   **Lower Portion:** The inferior, elongated portion acquires a secondary connection to the [[nasal cavity]] and becomes the definitive nasolacrimal duct. It eventually opens into the inferior meatus of the nose.
5. **Cranial Extremity Development:** At the most cranial end of the cord, localized buds arise and grow toward the margins of the eyelids. These become canalized to form the lacrimal canaliculi, establishing their surface openings known as the puncta lacrimalia on the eyelid margins.

### Summary of Derivatives

| Embryonic Structure | Definitive Adult Structure | Germ Layer Origin |
| :--- | :--- | :--- |
| Upper part of canalized cord | Lacrimal sac | Ectoderm |
| Lower part of canalized cord | Nasolacrimal duct | Ectoderm |
| Cranial buds of the cord | Lacrimal canaliculi and Puncta lacrimalia | Ectoderm |

### Clinical Anatomy & Congenital Anomalies

*   **[[Congenital Nasolacrimal Duct Obstruction]]:** This is a highly common condition, reported in 5–20% of newborns. It occurs due to the failure of the nasolacrimal duct to fully canalize at birth, typically leaving a membranous blockage (often at the valve of Hasner near the inferior meatus). The condition usually resolves spontaneously during the early months of life.
*   **Oblique Facial Cleft:** If the maxillary process and the lateral nasal process fail to fuse over the naso-optic furrow, the lacrimal duct remains exposed to the surface, presenting as an open furrow or cleft on the face.
*   **Agenesis or Atresia:** Rare failure in the formation of the nasolacrimal ridge can lead to complete absence (agenesis) or segmental atresia of the lacrimal passages.
*   **Supernumerary Passages:** Abnormal budding can result in the formation of supernumerary puncta lacrimalia or lacrimal canaliculi.

> **Mnemonic for Origin:**
> **M**ax and **L**arry built a **S**ac and a **D**uct!
> **M**axillary process + **L**ateral nasal process form the lacrimal **S**ac and nasolacrimal **D**uct.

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
