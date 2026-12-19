---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1095
---
# Submental Triangle

The submental triangle is a single, unpaired median space located in the suprahyoid region of the neck. It is uniquely situated across the midline, with half of the triangle on the right side and the other half on the left side of the neck.

#### Boundaries
| Aspect | Anatomical Structure |
| :--- | :--- |
| **Apex (Superior)** | Symphysis menti (the chin) |
| **Base (Inferior)** | Body of the [[hyoid bone]] |
| **Lateral (Sides)** | Right and left anterior belly of the digastric muscle |
| **Floor** | Right and left [[mylohyoid muscle]]s and their median fibrous raphe |
| **Roof** | Skin, superficial fascia (with decussating fibers of the platysma), and investing layer of deep cervical fascia |

#### Contents
The contents of this triangle are relatively sparse but carry high clinical significance:
*   **submental lymph nodes**: A small group of 3-4 nodes situated in the superficial fascia. They receive afferent lymphatic drainage from the tip of the tongue, the central portion of the lower lip, the floor of the mouth, and the lower incisor teeth.
*   **Submental Veins**: Small venous tributaries that unite to form the commencement of the anterior jugular vein.

> [!warning] Diagram Alert
> boundaries and floor of the submental triangle showing the anterior bellies of the digastric muscles and the median raphe

#### Clinical Anatomy
*   **Lymphadenopathy:** Enlargement of the submental lymph nodes is a common clinical finding. It serves as a diagnostic indicator for primary infections (e.g., severe dental caries, syphilis) or metastatic spread of squamous cell carcinoma originating from the tip of the tongue or the central lower lip.
*   **Anterior Midline Swellings:** Pathologies such as an inflamed subhyoid bursa, a sublingual dermoid cyst, or a thyroglossal cyst often present as a distinct anterior midline swelling in the submental region.
*   **Ludwig's Angina:** Acute cellulitis originating in the submandibular space can spread seamlessly into the submental region due to the continuity of the fascial spaces, causing massive, life-threatening swelling below the chin.

#### Mnemonic
To easily recall the primary structures defining the submental triangle, remember the acronym **CHAM**:
*   **C** - **C**hin (Apex)
*   **H** - **H**yoid bone (Base)
*   **A** - **A**nterior belly of digastric (Lateral borders)
*   **M** - **M**ylohyoid muscle (Floor)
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
