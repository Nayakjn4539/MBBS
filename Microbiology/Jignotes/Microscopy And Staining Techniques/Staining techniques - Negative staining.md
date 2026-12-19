---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 22
---

# Staining techniques - Negative staining

### **Negative Staining**

#### **Components of Stain**
*   **Acidic dyes**: The procedure utilizes stains that have a negatively charged chromophore (anion).
*   **Common Dyes Used**: 
    *   **India ink**
    *   **Nigrosin** (a black dye).

#### **Mechanism of Stain Action**
*   Bacterial cells are rich in [[nucleic acids]] and naturally bear a negatively charged surface (due to phosphate groups). 
*   Since acidic dyes are also negatively charged, the dye is electrostatically repelled by the bacterial cell wall and capsule.
*   As a result, the dye cannot penetrate the organism. Instead, it settles around the cell, **staining the background material** a contrasting color while leaving the microorganisms completely colorless and unstained.

#### **Procedure**
*   A drop of the bacterial suspension or clinical specimen (such as [[cerebrospinal fluid]]) is placed on a clean glass slide.
*   A drop of the negative stain (**India ink** or **nigrosin**) is mixed thoroughly with the specimen.
*   A thin film is created, often by placing a cover slip over the fluid mixture.
*   The wet mount preparation is then examined directly under a light microscope.

#### **Observations**
*   The **background** of the smear gets stained and appears uniformly **dark or black**.
*   The **unstained organisms** or structures stand out in stark contrast, appearing as a **clear, refractile halo** against the dark background.

> [!warning] Diagram Alert
> Microscopic view of an India ink preparation showing clear, unstained round/oval yeast cells surrounded by a distinct refractile halo (capsule) against a completely black background

#### **Uses**
*   **Demonstration of Capsule**: It is the most widely used and excellent method to visualize bacterial capsules and yeast capsules, which do not take up simple basic stains.
    *   *Fungal Application*: Detection of the thick polysaccharide capsule of the yeast **[[Cryptococcus neoformans]]** directly from cerebrospinal fluid (CSF) samples in patients suspected of having [[cryptococcal meningitis]].
    *   *Bacterial Application*: Visualization of encapsulated bacteria like **Streptococcus pneumoniae**, **Klebsiella pneumoniae**, and **[[Bacillus anthracis]]**.
*   **Demonstration of Slender Bacteria**: It is highly useful for visualizing very thin and delicate organisms that are difficult to stain directly with ordinary Gram stains, such as **spirochetes** (e.g., **[[Treponema pallidum]]**).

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
