---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 78
---

# Elastic Cartilage

Also known as yellow fibrocartilage, elastic cartilage is a highly flexible, specialized [[connective tissue]] that provides resilience, pliability, and structural support to various organs. In its fresh, living state, it exhibits a distinct yellowish color.

> [!warning] Diagram Alert
> Microscopic view of elastic cartilage showing large chondrocytes inside lacunae, surrounded by a dense meshwork of dark-staining elastic fibers, with a distinct outer perichondrium

### Histological Features

*   **Chondrocytes**:
    *   The primary cells of elastic cartilage are larger than those found in [[hyaline cartilage]].
    *   They are housed within small spaces in the matrix called lacunae.
    *   They are typically arranged singly or in small groups of two. 
    *   In histological preparations, chondrocytes frequently appear surrounded by an empty space due to cellular shrinkage (a preparation artifact), though in vivo they completely fill the lacunae.
    *   **Function**: They actively produce elastic fibers, collagen fibers, and the extracellular ground substance.
*   **Extracellular Matrix**:
    *   **Fibers**: The matrix is defined by a dense, branching, and anastomosing meshwork of fine elastic fibers which imparts the characteristic yellow color and high flexibility. It also contains a minor population of type II collagen fibers.
    *   **Ground Substance**: Composed of proteoglycans and [[glycoproteins]].
*   **[[Perichondrium]]**:
    *   A fibrovascular layer is invariably present on the free surfaces of elastic cartilage.
    *   **Outer fibrous layer**: Composed of [[dense irregular connective tissue]] that houses [[blood vessels]].
    *   **Inner cellular layer (chondrogenic layer)**: Contains osteoprogenitor-like cells that divide and differentiate into new chondroblasts and chondrocytes, facilitating appositional growth.

### Staining Properties

*   **Hematoxylin and Eosin (H&E) staining**: The defining elastic fibers cannot be clearly differentiated using routine H&E stains. 
*   **Special Stains**: Required to accurately demonstrate the rich elastic network within the matrix.
    *   **Orcein stain**: Stains the elastic fibers a dark brown color.
    *   **Verhoeff's method**: Stains the elastic fibers black.
    *   **Resorcin-fuchsin stain**: Another specialized stain that selectively highlights the elastic fibers.

### Anatomical Locations

Elastic cartilage is found exclusively in structures requiring structural rigidity combined with high flexibility. 

*   Pinna of the [[external ear]]
*   Walls of the external acoustic meatus
*   Auditory tube (also known as the [[Eustachian tube]])
*   [[Epiglottis]]
*   Tips of the arytenoids, the corniculate cartilage, and the [[cuneiform cartilage]] of the [[larynx]]

*Mnemonic:* Remember the **3 E's** for the primary locations of Elastic Cartilage:
*   **E**ar (pinna and external acoustic meatus)
*   **E**ustachian tube (auditory tube)
*   **E**piglottis

### Applied Anatomy and Clinical Significance

*   **Resistance to Calcification**: Unlike hyaline cartilage, which is prone to calcify with advancing age, elastic cartilage does *not* undergo calcification or ossification during the aging process.
*   **Deformation Recovery**: Due to the high density of elastic fibers, the tissue regains its original shape almost immediately after being bent or deformed (e.g., folding the external ear forward and releasing it).

### Comparison of Cartilage Types

| Feature | Hyaline Cartilage | Elastic Cartilage | [[Fibrocartilage]] |
| :--- | :--- | :--- | :--- |
| **Gross Appearance (Fresh)** | Bluish-white, translucent, shiny | Yellowish, opaque | Glistening white, opaque |
| **Predominant Fibers** | Type II collagen fibers | Elastic fibers (meshwork) & few Type II collagen fibers | Type I collagen fibers & Type II collagen fibers (wavy bundles) |
| **Chondrocyte Arrangement** | Groups of 2-8 (cell nests / isogenous groups) | Singly or in pairs | Singly or in distinct rows between collagen bundles |
| **Perichondrium** | Present (except at articular cartilages & epiphyseal plates) | Present | Absent |
| **Aging Changes** | High tendency for calcification and ossification | Does not calcify or ossify | Great tensile strength, pathological calcification possible |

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
