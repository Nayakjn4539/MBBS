---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 940
---

# Molluscum Contagiosum

### Definition and Etiology
Molluscum contagiosum is a common, highly contagious, and usually self-limiting viral disease affecting the skin and mucous membranes. 
*   **Causative Organism:** It is caused by a poxvirus, which is a double-stranded DNA virus.
*   **Transmission:** The [[Hospital Infection Control|infection]] is acquired primarily through direct contact.
*   **Target Population:** It is most frequently observed in children and young adults. 

---

### Clinical Features and Gross Morphology
The clinical presentation of molluscum contagiosum is highly characteristic and often easily identifiable upon physical examination. 

*   **Distribution:** Lesions have a strong predilection for the face, trunk, and anogenital areas.
*   **Lesion Characteristics:** 
    *   Presents as multiple, discrete, waxy, and smooth papules.
    *   They are typically pink to skin-colored, firm, and often pruritic (itchy).
    *   Size generally ranges from small to moderate, about 2 mm to 5 mm in diameter.
*   **Hallmark Feature:** The fully developed lesions are dome-shaped papules featuring a distinct central umbilication (a small depression in the center).
*   **Expression:** Upon pressing the lesion, a small amount of cheesy, curd-like, or paste-like keratinous material can be mechanically expressed from the central umbilication.

> [!warning] Diagram Alert
> illustration of a dome-shaped papule with central umbilication on the skin surface, alongside a cross-section showing the cup-shaped downward growth of the epidermis into the dermis

---

### Microscopic Features (Histopathology)
The microscopic picture of a molluscum contagiosum lesion is specific and diagnostic.

*   **Architectural Changes:** The lesion displays a sharply circumscribed, lobulated, and cup-shaped mass of proliferating [[Simple diffusion|epithelial cells]]. This hyperplastic [[epidermis]] grows downward into the underlying dermis.
*   **Cellular Changes:** As the infected epithelial cells differentiate and move upward within this cup-like mass, their [[cytoplasm]] becomes progressively filled by viral inclusions. This accumulation enlarges the epithelial cells and displaces the [[nucleus]] to the periphery.
*   **Molluscum Bodies / Henderson-Paterson bodies:**
    *   These are diagnostically specific, pathognomonic intracytoplasmic eosinophilic inclusion bodies that contain numerous viral particles.
    *   They appear ellipsoid and are primarily located in the cells of the stratum granulosum and the stratum corneum.
*   **Staining Characteristics:** 
    *   On standard H&E stain, the inclusions appear faintly granular and eosinophilic when in the blue-purple stratum granulosum.
    *   As they move up into the red stratum corneum, they acquire a pale blue appearance.

| Feature Category | Descriptive Findings |
| :--- | :--- |
| **Macroscopic / Gross** | Firm, discrete, pearly/waxy dome-shaped papules (2-5 mm) with central umbilication; cheesy core. |
| **Microscopic Architecture** | Lobulated, cup-shaped mass of epidermis growing downward into the dermis. |
| **Pathognomonic Cells** | Enlarged epithelial cells with displaced nuclei and large intracytoplasmic inclusions. |
| **Inclusion Bodies** | Molluscum bodies (or Henderson-Paterson bodies) in the stratum corneum and stratum granulosum. |

---

### Laboratory Diagnosis and Prognosis
*   **Cytology:** The paste-like material expressed from the core of the lesion can be smeared onto a glass slide. When stained with a Giemsa stain, these smears clearly show the diagnostic molluscum bodies.
*   **Histopathology:** A skin biopsy demonstrating the characteristic downward cup-like growth and intracytoplasmic eosinophilic inclusion bodies confirms the diagnosis.
*   **Prognosis:** The condition is self-limiting, and most lesions will spontaneously regress over time without intervention.

> **💡 Mnemonic to remember Molluscum Contagiosum:**
> Think of the **"5 P's of Poxvirus"**:
> **P**oxvirus (the cause)
> **P**early, **P**ink **P**apules (the appearance)
> **P**aste-like material (the core)
> **P**aterson-Henderson bodies (the histology)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
