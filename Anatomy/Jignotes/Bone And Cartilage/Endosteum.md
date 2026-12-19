---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 12
---

# Endosteum

**Location and Structure**
The endosteum is a thin, highly cellular membranous layer that lines the internal cavities of [[bone]]. 
* It specifically covers the inner surface of bone facing the marrow cavity and lines the internal spaces of spongy bone, directly covering the trabeculae.
* The layer forms a continuous, epithelium-like lining over the internal bone surfaces, canals, and canaliculi.
* Compared to the outer [[periosteum]], the endosteum is notably thinner but much more cellular.
* Despite being a thin layer, it provides a massive total surface area of approximately 7.5 m² across the skeleton.

> [!warning] Diagram Alert
> diagram showing the cross-section of a long bone with zoomed-in layers differentiating the outer periosteum, compact bone, inner endosteum, and the marrow cavity

**Cellular Composition**
The endosteum is composed of a single-cell thick layer supported by a fine network of reticular fibers (type III collagen fibers). The cellular component includes several distinct populations:
* **Osteoprogenitor cells**: Stem cells that act as the principal reservoir of new bone-forming cells for tissue repair and remodeling.
* **[[Osteoblasts]]**: Active bone-forming cells that synthesize the bone matrix.
* **[[Osteoclasts]]**: Large, multinucleated cells responsible for bone resorption and breakdown.
* **Bone-lining cells** (*Endosteal cells*): Resting, flat squamous cells derived from osteoblasts. They cover the surfaces of bone at sites where active bone formation or resorption is currently paused.

> **Mnemonic to remember the cells of the Endosteum:** 
> Think of the endosteum having **POOR** cells covering the inside!
> **P** – **Progenitor cells** (Osteoprogenitors)
> **O** – **Osteoblasts**
> **O** – **Osteoclasts**
> **R** – **Resting squamous cells** (Bone-lining cells)

**Physiological Functions**
The endosteum is metabolically the most active layer of bone. Its primary roles include:
* **Bone Remodeling and Turnover:** The quiescent osteoblasts and osteoprogenitor cells located here serve as a critical reservoir for new cell generation during the ongoing process of internal bone remodeling and repair of resting adult bone.
* **Mineral Homeostasis:** Because of its immense surface area, the endosteum is heavily involved in [[calcium homeostasis]] and phosphate regulation. The endosteal cells actively regulate the movement of calcium, phosphates, and essential nutrients in and out of the bone matrix.

### Comparison: Periosteum vs. Endosteum

| Feature | Periosteum | Endosteum |
| :--- | :--- | :--- |
| **Location** | Outer surface of bone (except articular surfaces) | Inner surface facing the marrow cavity and spongy bone |
| **Thickness** | Thicker | Thinner |
| **Cellularity** | Less cellular overall (features an outer fibrous layer) | More cellular (single cell thick layer) |
| **Metabolic Activity** | Active | Metabolically the most active layer |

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
