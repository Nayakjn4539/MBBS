---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 19
---

# Cartilage

### General Aspects of Cartilage

Cartilage is a firm, specialized form of connective tissue that develops from primitive mesenchyme. It is primarily designed to bear mechanical stress, providing a framework that combines considerable tensile strength with flexibility. 

*   **Avascularity:** Cartilage is predominantly nonvascular; its nutrition depends on the diffusion of nutrients and metabolites through its highly hydrated ground substance. However, some cartilage canals carrying blood vessels may occasionally enter the structure.
*   **Aneural and Alymphatic:** It has no nerves or lymphatic vessels, making it insensitive to pain.
*   **Hydration:** The extracellular matrix holds a massive amount of water bound by proteoglycans, creating a compressive turgor that allows the tissue to distribute mechanical loads evenly.

> [!warning] Diagram Alert
> flowchart showing the classification of cartilage into hyaline, elastic, and fibrocartilage

### Structural Components

The structure of cartilage is characterized by a sparse population of cells suspended in an abundant extracellular matrix.

#### 1. Cells of Cartilage
*   **Chondroblasts:** These are immature, actively dividing cells that synthesize and secrete the extracellular matrix.
*   **Chondrocytes:** As chondroblasts mature and lose their ability to divide, they become chondrocytes. These cells maintain the matrix and reside in small spaces called lacunae. The nucleus of a cartilage cell is initially euchromatic but becomes heterochromatic as the cell matures.

#### 2. Extracellular Matrix
The matrix is composed of fibers and ground substance:
*   **Ground Substance:** A firm, gel-like meshwork rich in proteins and carbohydrates, primarily [[glycosaminoglycans]] (GAGs) such as chondroitin sulphate and keratan sulphate. These bind with water to provide flexibility and shock absorption.
*   **Connective Tissue Fibers:** Dependent on the type of cartilage, the matrix contains Type II collagen fibers, Type I collagen fibers, or elastic fibers.

#### 3. [[Perichondrium]]
Most cartilage is enveloped by a fibrous connective tissue membrane called the perichondrium (similar to the periosteum of bone). It is absent in [[fibrocartilage]] and the articular surfaces of [[hyaline cartilage]]. It consists of two layers:
1.  **Outer fibrous layer:** Composed of dense Type 1 collagen fibers.
2.  **Inner cellular layer (chondrogenic layer):** Contains chondroblast cells responsible for forming new cartilage.

### Types of Cartilage

Based on the composition of the matrix and the predominant fiber type, cartilage is classified into three categories:

#### A. Hyaline Cartilage
This is the most abundant type of cartilage in the body. It has a glassy, shiny, and opalescent appearance because the refractive index of its collagen fibers is similar to that of the ground substance.
*   **Matrix:** Basophilic (stains blue in H&E staining). It is divided into the darker **territorial matrix** (adjacent to chondrocytes) and the lighter **interterritorial matrix** (between cells). 
*   **Fibers:** Primarily composed of fine Type II collagen fibers.
*   **Cells:** Chondrocytes are larger in the center and often arranged in clusters called **isogenous groups** or cell nests.
*   **Properties:** Flexible but firm; calcifies upon aging. Forms the temporary skeleton of the fetus before endochondral ossification occurs.
*   **Locations:** Articular cartilages of long bones, costal cartilages, tracheal rings, [[thyroid cartilage]].

#### B. [[Elastic Cartilage]] (Yellow Fibrocartilage)
*   **Matrix:** Contains numerous branching elastic fibers interwoven with Type II collagen fibers. 
*   **Cells:** Chondrocytes are large, closely packed, and mostly arranged singly inside lacunae.
*   **Staining:** Elastic fibers are not clearly visualized with standard H&E stains and require special stains like **Verhoeff's stain**, **resorcin-fuchsin**, or **orcein**.
*   **Properties:** Highly flexible; it quickly regains its proper position/shape after being deformed. Unlike hyaline cartilage, it does *not* calcify upon aging.
*   **Locations:**
    *   *Mnemonic: Remember the **3 E's** for Elastic Cartilage!*
    *   **E**xternal ear (pinna)
    *   **E**piglottis
    *   **E**ustachian tube (auditory tube)
    *   Also found in the corniculate cartilages and cuneiform cartilages of the larynx.

#### C. Fibrocartilage (White Fibrocartilage)
This cartilage represents a transitional tissue between hyaline cartilage and dense connective tissue (like tendons and ligaments).
*   **Matrix:** Alternating layers of cartilage matrix and dense, wavy bundles of thick Type 1 collagen fibers.
*   **Cells:** Chondrocytes are of similar size and neatly distributed in linear rows between the collagen bundles.
*   **Properties:** Lacks a perichondrium. It possesses tremendous tensile strength and considerable elasticity, making it the strongest cartilage type.
*   **Locations:** Intervertebral discs, [[symphysis pubis]], glenoid labrum, and articular discs.

> [!warning] Diagram Alert
> microscopic structure comparison of hyaline, elastic, and fibrocartilage showing cell arrangement and fiber density

### Comparative Summary of Cartilage Types

| Feature | Hyaline Cartilage | Elastic Cartilage | Fibrocartilage |
| :--- | :--- | :--- | :--- |
| **Appearance** | Bluish-white, translucent, shiny | Yellowish, opaque | Glistening white, opaque |
| **Main Fiber Type** | Type II collagen fibers | Elastic fibers + Type II collagen | Type 1 collagen fibers |
| **Perichondrium** | Present (except articular surfaces) | Present | Absent |
| **Cell Arrangement** | Clusters (isogenous groups) | Singly arranged, larger cells | Arranged in linear rows |
| **Elasticity** | Flexible | Most flexible | Firmest and strongest |

### Growth Patterns of Cartilage

Cartilage exhibits a characteristic pattern of growth, occurring via two distinct mechanisms:
1.  **Interstitial growth:** Newly formed cartilage grows from within by the active division and proliferation of chondrocytes throughout the existing matrix substance.
2.  **Appositional growth:** Growth occurs at the surface of mature cartilage. New cartilage is deposited over the existing surface by chondroblasts residing in the inner cellular layer of the perichondrium.

### Applied Anatomy & Clinical Pathology

*   **Calcification & Aging:** Hyaline cartilage has a strong tendency to calcify as part of the aging process (or naturally during endochondral ossification), causing chondrocytes to die and be replaced by bone. Elastic cartilage does not undergo calcification with age.
*   **Poor Regeneration:** Because articular cartilage lacks a perichondrium and all cartilage lacks a direct blood supply, its regenerative capacity following mechanical injury or trauma is highly inadequate.
*   **Chondromas:** These are benign tumors arising from cartilaginous tissue, histologically characterized by clusters of chondrocytes embedded within abundant intercellular stroma.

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
