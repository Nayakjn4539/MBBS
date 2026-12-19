---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 25
---

# Staining techniques - Flagella staining

### **Flagella Staining**

**Bacterial flagella** are extremely fine appendages, typically measuring about 0.02 µm (20 nm) in diameter, rendering them well beyond the resolution limit of a standard **light microscope**. To visualize them, specialized **impregnation methods** are utilized to artificially increase their thickness.

#### **Components of the Stain**
The most commonly utilized stains for this purpose are the **Leifson and Ryu impregnation stain**. The major components typically include:
*   **Mordant**: An unstable colloidal suspension of **tannic acid salts**.
*   **Primary Stain**: **Basic fuchsin** or **silver salts** (used in silver impregnation methods).

#### **Mechanism of Stain Action**
*   **Impregnation and Thickening**: Because native flagella are too thin to be seen, the fundamental principle relies on **mordanting**. 
*   **Precipitation**: When the bacterial cells are treated with the colloidal suspension of **tannic acid salts**, a heavy precipitate forms directly on the **bacterial cell wall** and along the length of the flagella.
*   **Visualization**: This heavy deposition significantly increases the apparent diameter of the flagella. Once thickened, the subsequent application of a basic dye (like **basic fuchsin**) or **silver salts** coats the structures, imparting color and making the flagella highly visible under the **light microscope**.

#### **Procedure**
1.  **Preparation**: Prepare a thin smear of the **bacterial suspension** (care must be taken to avoid mechanical damage to the fragile flagella).
2.  **Application of Mordant**: Treat the cells with the **tannic acid salts** suspension to allow the heavy precipitate to coat the flagella.
3.  **Staining**: Apply the primary stain (e.g., **basic fuchsin**) to colorize the artificially thickened structures.
4.  **Washing and Observation**: Carefully wash the slide and observe under the **light microscope**.

> [!warning] Diagram Alert
> schematic diagram illustrating the mechanism of flagella staining, showing the thin native flagellum, the deposition of tannic acid salts, and the final thickened structure colored by basic fuchsin

#### **Observations**
*   The **bacterial cells** and their thickened flagella take up the color of the primary stain (e.g., pink/red if **basic fuchsin** is used, or dark/black if **silver salts** are used).
*   The specific **flagellar arrangement** can be distinctly observed, which is crucial for morphological identification. Common arrangements include:
    *   ***Monotrichous*** (single polar flagellum)
    *   ***Lophotrichous*** (tuft of flagella at one pole)
    *   ***Amphitrichous*** (flagella at both poles)
    *   ***Peritrichous*** (flagella distributed over the entire cell surface)

#### **Uses and Applications**
*   **Demonstration of Motility Structures**: Confirms the presence of **bacterial flagella** on motile organisms.
*   **Taxonomic Classification**: Determines the specific **flagellar arrangement** (e.g., peritrichous vs. polar), which is a critical structural criterion for the identification and classification of bacterial species.
*   **Alternative to Live Tracking**: While motility can be observed in living cells via a **[[hanging drop preparation]]** or **dark-field microscopy**, **flagella staining** provides a fixed, permanent slide to clearly visualize the actual appendages causing the motility.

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
