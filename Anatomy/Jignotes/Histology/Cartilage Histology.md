---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 74
---
# Cartilage Histology

### General Aspects of Cartilage

[[Cartilage]] is a specialized form of firm, resilient connective tissue that provides structural support and bears mechanical stress without permanent distortion.

- **Origin:** Develops from primitive [[mesenchyme]].
- **Composition:** Consists of cells (chondrocytes and chondroblasts), connective tissue fibers, and an abundant, highly hydrated extracellular matrix (ground substance).
- **Ground Substance:** Made primarily of proteoglycans (like aggrecan), [[glycosaminoglycans]] (chondroitin sulfate, keratan sulfate), and multiadhesive glycoproteins. Its highly hydrated nature (60-80% water) allows for the diffusion of metabolites and provides shock absorption.
- **Vascularity and Innervation:** Typically avascular, non-lymphatic, and non-nervous. Chondrocytes receive nutrition and eliminate waste entirely via diffusion through the extracellular matrix.
- **Growth Patterns:**
  1.  **Interstitial growth:** Growth from within. Existing chondrocytes divide mitotically and secrete new matrix, expanding the cartilage from the inside. Predominant in young, developing cartilage and epiphyseal plates.
  2.  **Appositional growth:** Growth at the surface. Cells of the inner layer of the [[perichondrium]] differentiate into chondroblasts, which deposit new matrix on the existing cartilage surface.

### The Perichondrium

Most cartilage is enclosed by a dense connective tissue capsule called the perichondrium. It is essential for the growth and maintenance of the cartilage.

- **Outer fibrous layer:** Composed of dense irregular connective tissue, rich in type I collagen fibers and fibroblasts. Contains blood vessels that supply nutrients to the cartilage.
- **Inner cellular (chondrogenic) layer:** Contains osteoprogenitor cells and chondroblasts that can differentiate into new chondrocytes for appositional growth.
- _Exceptions:_ The perichondrium is **absent** in [[fibrocartilage]] and over the articular surfaces of [[hyaline cartilage]] in synovial joints.

> [!warning] Diagram Alert
> Cross-section of a developing cartilage showing the outer fibrous perichondrium, inner cellular perichondrium, and underlying matrix with chondrocytes in lacunae

---

### Types of Cartilage

Based on the composition of the extracellular matrix and the predominant fiber type, cartilage is classified into three distinct types:

#### 1. Hyaline Cartilage

The most abundant type of cartilage in the human body. In a fresh state, it has a glassy, homogenous, bluish-white appearance (hyalos = glass).

- **Fibers:** Contains delicate type II collagen fibers. Because these fibers have the same refractive index as the surrounding ground substance, they are invisible on standard H&E staining, giving the matrix its characteristic glassy look.
- **Cells:** Chondrocytes are situated in spaces within the matrix called lacunae. They often divide and remain in clusters of 2 to 8 cells known as isogenous groups or cell nests.
- **Matrix Staining (H&E):** The matrix is highly basophilic (blue/purple) due to acidic sulfated proteoglycans. It is divided into three zones based on staining intensity:
  - **Capsular matrix (Pericellular):** A thin, intensely basophilic ring immediately surrounding each chondrocyte.
  - **Territorial matrix:** Darkly stained matrix directly surrounding the isogenous groups.
  - **Interterritorial matrix:** Lighter, less basophilic matrix filling the space between different cell clusters.
- **Clinical/Aging:** Prone to calcification and ossification with advancing age.
- **Locations:** Fetal skeleton, articular surfaces of synovial joints, costal cartilages, [[trachea]], bronchi, and the [[thyroid cartilage]] of the larynx.
- **Mnemonic for locations:** **ART C**artilage
  - **A**rticular surfaces
  - **R**espiratory tract (trachea, bronchi)
  - **T**hyroid cartilage/larynx
  - **C**ostal cartilages

#### 2. Elastic Cartilage

Also known as yellow fibrocartilage. It is highly flexible and regains its shape quickly after being deformed.

- **Fibers:** The matrix contains a dense, branching, and anastomosing network of elastic fibers, along with some type II collagen fibers.
- **Staining:** Elastic fibers cannot be clearly visualized with standard H&E. They require special stains like Verhoeff's stain, Orcein (dark brown), or Resorcin-fuchsin.
- **Cells:** Chondrocytes are generally larger and more tightly packed than in hyaline cartilage. They are typically arranged singly or in pairs within their lacunae.
- **Perichondrium:** Always present.
- **Clinical/Aging:** Does **not** calcify with age.
- **Locations:** Pinna of the external ear, external acoustic meatus, auditory tube (Eustachian tube), [[epiglottis]], and the corniculate and cuneiform cartilages of the larynx.
- **Mnemonic for locations:** The **3 E**'s
  - **E**ar (pinna and external acoustic meatus)
  - **E**piglottis
  - **E**ustachian tube (auditory tube)

> [!warning] Diagram Alert
> Microscopic view of elastic cartilage highlighting large chondrocytes and a dense meshwork of dark-staining elastic fibers

#### 3. Fibrocartilage

Also known as white fibrocartilage. It acts as a transitional tissue between dense regular connective tissue (like tendons) and hyaline cartilage.

- **Fibers:** Characterized by alternating layers of cartilage matrix and thick, wavy bundles of type I collagen fibers (provides great tensile strength), alongside some type II collagen fibers.
- **Cells:** Chondrocytes are smaller, less numerous, and typically arranged in single, parallel rows squeezed between the thick bundles of collagen fibers.
- **Perichondrium:** **Absent**.
- **Locations:** Intervertebral discs (annulus fibrosus), [[pubic symphysis]], glenoid labrum, acetabular labrum, and menisci of the knee joint.

---

### Comparison of Cartilage Types

| Feature                    | Hyaline Cartilage                          | [[Elastic Cartilage]]                            | Fibrocartilage                                       |
| :------------------------- | :--------------------------------------------- | :----------------------------------------------- | :------------------------------------------------------- |
| **Gross Appearance**       | Glassy, translucent, bluish-white              | Yellowish, opaque                                | Opaque, whitish                                          |
| **Major Fibers**           | Type II collagen fibers                    | Elastic fibers & Type II collagen fibers | Type I collagen fibers & Type II collagen fibers |
| **Cell Arrangement**       | Singly or in isogenous groups (cell nests) | Singly or closely packed pairs                   | Linear, parallel rows                                    |
| **Perichondrium**          | Present (except on articular surfaces)         | Always Present                                   | **Absent**                                               |
| **Calcification on Aging** | Yes                                            | No                                               | Yes (some localized areas)                               |
| **Primary Function**       | Smooth surface, support, bone template         | Extreme flexibility, structural support          | Tensile strength, shock absorption                       |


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
