---
status: pending
tags: []
subject: Biochemistry
topic: Special Membrane Structures
up: 36
---

# Microvilli

**Definition and Formation**
*   Microvilli are small, finger-like extensions or evaginations of the exposed [[plasma membrane]].
*   Their formation is made possible by the highly fluid nature of biological membranes, which allows the membrane to easily fold and evaginate, a property also utilized to form the pseudopodia of [[macrophages]].

**Anatomical Location and Structure**
*   **Primary Sites:** They are predominantly found on the luminal (apical) surface of [[Simple diffusion|epithelial cells]], most notably lining the [[intestinal mucosa]] (as [[Absorption of Carbohydrates|enterocytes]]) and the renal tubules.
*   **Brush Border:** A dense, regular array of microvilli covering a cell's surface is collectively referred to as a brush border due to its brush-like microscopic appearance.
*   **Asymmetrical Distribution:** The distribution of microvilli on polarized cells is highly unequal. The luminal membrane facing the gut or tubule lumen is packed with them, whereas the contraluminal (basolateral) membrane facing the interstitium and capillaries has very few microvilli.

> [!warning] Diagram Alert
> illustration of a polarized enterocyte showing the apical brush border composed of numerous microvilli compared to a smooth basolateral membrane

**Core Functions**
*   **Surface Area Amplification:** The primary function of microvilli is to massively expand the cellular surface area to maximize the absorption of nutrients, vitamins, and electrolytes.
*   **Terminal Surface Digestion:** The outer surface of the brush border is studded with various hydrolytic enzymes that perform the final stages of digestion directly at the absorptive surface, allowing immediate uptake of the resulting monomers.

**Brush Border Enzymes**
The plasma membrane of the microvilli contains specific enzymes that protrude up to 100 Å into the lumen, held in place by anchoring polypeptides. These specialized membrane-bound enzymes include:
1.  **Carbohydrate-digesting enzymes:** Oligosaccharidases and disaccharidases (e.g., lactase, sucrase).
2.  **Protein-digesting enzymes:** Aminopeptidases and dipeptidases.
3.  **Lipid-digesting enzymes:** Esterases.

| Feature | Anatomical & Physiological Details |
| :--- | :--- |
| **Structure** | Finger-like membrane evaginations |
| **Key Locations** | Intestinal mucosa (enterocytes), renal tubules |
| **Collective Term** | Brush border |
| **Primary Role** | Expand surface area for absorption and facilitate surface digestion |

*Mnemonic to remember Brush Border features:*
**"BRUSH"**
**B**roadens surface area for absorption
**R**enal tubules and intestinal mucosa
**U**p to 100 Å enzyme protrusions
**S**ugar enzymes (Oligosaccharidases)
**H**ydrolytic peptide enzymes (Aminopeptidases)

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
