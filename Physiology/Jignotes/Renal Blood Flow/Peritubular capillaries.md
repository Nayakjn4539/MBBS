---
status: pending
tags: []
subject: Physiology
topic: Renal Blood Flow
up: 324
Date: 2026-11-10
Time: 21:05
video link:
---
# Peritubular capillaries

### Origin and Anatomical Arrangement
In the [[renal circulation]], the blood supply follows a unique portal system arrangement consisting of two capillary beds in series. 
* The glomerular capillaries coalesce to form the efferent arteriole.
* The efferent arteriole then branches into the second capillary network, known as the peritubular capillaries.
* These capillaries lie in extremely close physical contact with the renal tubules to facilitate the rapid exchange of fluid, electrolytes, and solutes between the tubular lumen and the [[extracellular fluid]] (ECF).
* Ultimately, the peritubular capillaries coalesce and drain into the interlobular veins (also referred to as radial veins).

> **Mnemonic to remember the sequence of the renal microcirculation:**
> **A**ll **G**ood **E**xams **P**ass **I**mmediately.
> **A**fferent arteriole $\rightarrow$ **G**lomerular capillaries $\rightarrow$ **E**fferent arteriole $\rightarrow$ **P**eritubular capillaries $\rightarrow$ **I**nterlobular veins.

### Variations Based on Nephron Type
The architecture of the peritubular capillaries changes drastically depending on which type of nephron they are supplying:

* **Cortical nephrons**: For the nephrons located in the outer renal cortex (which have short loops of Henle), the entire tubular system is surrounded by an extensive, highly branched network of standard peritubular capillaries.
* **Juxtamedullary nephrons**: For the nephrons located deep in the cortex near the medulla (which have long loops of Henle), the long efferent arterioles extend downward into the outer medulla and divide into a highly specialized network of peritubular capillaries called the **[[vasa recta]]**. The vasa recta form long, hairpin loops that descend into the medulla side-by-side with the loops of Henle before returning toward the cortex to empty into the cortical veins.

> [!warning] Diagram Alert
> Schematic showing a cortical nephron surrounded by a dense web of peritubular capillaries alongside a juxtamedullary nephron with its efferent arteriole forming the long, straight vasa recta descending into the medulla

### Physiological Functions
The peritubular capillaries are vital for maintaining body fluid homeostasis and keeping the renal tissue alive. Their primary roles include:

1. **[[Tubular Reabsorption]]**: They serve as the critical pathway for the return of reabsorbed water and solutes (which were initially filtered out of the blood at the glomerulus) back into the systemic circulatory system. 
2. **[[Tubular Secretion]]**: They deliver specific circulating substances, drugs, and metabolic waste products from the blood directly to the individual nephron segments so that these substances can be secreted into the tubular fluid and excreted in the urine.
3. **Nutrient and Oxygen Delivery**: Because the kidneys have a high metabolic demand (especially for active transport of ions), the peritubular capillaries convey oxygen and essential nutrients to the epithelial cells of the nephron segments, primarily within the renal cortex.

### Comparison of Renal Capillary Beds

| Capillary Bed | Input Vessel | Output Vessel | Primary Function |
| :--- | :--- | :--- | :--- |
| **Glomerular capillaries** | Afferent arteriole | Efferent arteriole | Ultrafiltration of plasma to form the initial tubular fluid |
| **Peritubular capillaries** | Efferent arteriole (from cortical nephrons) | Interlobular vein | Reabsorption, secretion, and nutrient/oxygen delivery to cortical tubules |
| **Vasa recta** | Efferent arteriole (from juxtamedullary nephrons) | Cortical veins / Interlobular vein | Nutrient delivery to medulla and maintenance of the medullary osmotic gradient for urine concentration |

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
