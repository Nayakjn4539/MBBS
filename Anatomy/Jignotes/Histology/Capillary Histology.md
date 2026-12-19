---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 100
---

# Capillary Histology

# Histology of Capillaries

## General Features of Capillaries
* Capillaries are the smallest [[blood vessels]] in the human body, with an average diameter of 8 µm (ranging from 4 µm to 10 µm).
* Because the capillary lumen can be narrower than the typical diameter of red blood cells (7.2 µm), these cells often must fold upon themselves to pass through.
* They form an extensive microcirculatory network connecting arterioles to venules to facilitate the exchange of nutrients, gases, and waste products within tissues.
* **Basic Structure:** The capillary wall consists solely of endothelium (a single layer of [[simple squamous epithelium]]) resting on a supportive basal lamina.
* Unlike larger vessels, they strictly lack a tunica media and a tunica adventitia.

## Specialized Associated Cells: Pericytes
* Pericytes are specialized, undifferentiated mesenchymal cells found closely associated with the walls of some capillaries and post-capillary venules.
* They lie completely embedded within the basal lamina of the endothelial cells.
* Morphologically, they possess a long, oval euchromatic nucleus and several cytoplasmic processes that clasp around the capillary tube.
* **Function:** They provide structural support, help regulate capillary blood flow via contractile properties, and possess the remarkable ability to differentiate into smooth muscle cells or fibroblasts during wound healing and angiogenesis.

## Classification of Capillaries
Based on the morphological continuity of the endothelial cells and their underlying basal lamina, capillaries are classified into three distinct types:

### 1. Continuous Capillaries
* **Endothelium:** Forms a complete, uninterrupted cellular lining. 
* **Basal Lamina:** Completely continuous and intact.
* **Junctions:** Adjacent endothelial cells are strongly bound together by tight junctions (zonulae occludentes), which restrict the paracellular passage of large molecules (>10 kDa) and form strict barriers (e.g., the blood-brain barrier).
* **Transport:** The cytoplasm exhibits numerous pinocytic vesicles that are essential for the bidirectional transport of fluids and macromolecules via transcytosis.

### 2. Fenestrated Capillaries (Visceral Capillaries)
* **Endothelium:** The endothelial cells are pierced by numerous circular pores or fenestrations (approximately 70–100 nm in diameter) that allow for rapid exchange of molecules.
* **Basal Lamina:** Remains fully continuous, acting as a selective filtration barrier.
* **Diaphragms:** In most tissues, these fenestrations are bridged by a highly permeable, ultra-thin non-membranous [[diaphragm]]. 
* *Notable Exception:* The fenestrated capillaries of the renal glomeruli completely lack these diaphragms, which optimally facilitates massive blood ultrafiltration.

### 3. Sinusoids (Discontinuous Capillaries)
* **Structure:** These are larger, irregularly shaped, and tortuous vessels designed for sluggish blood flow, which maximizes the time available for the exchange of large macromolecules and whole cells.
* **Endothelium:** Features large, irregular intercellular gaps and slits between the endothelial cells.
* **Basal Lamina:** Highly discontinuous or completely absent.
* **Associated Cells:** Often associated with specialized resident macrophages. For example, the sinusoidal walls in the [[liver]] contain phagocytic [[Kupffer cells]] and Vitamin A-storing Ito cells located just outside the endothelium in the space of Disse.

> [!warning] Diagram Alert
> structural differences between continuous fenestrated and sinusoidal capillaries highlighting the endothelial continuity and basal lamina

## Anatomical Distribution

| Capillary Type | Key Histological Feature | Primary Locations |
| :--- | :--- | :--- |
| **Continuous Capillaries** | Intact cells and basal lamina, rich in pinocytic vesicles | [[Connective tissue]], muscle tissue, [[skin]], lungs, [[central nervous system]] |
| **Fenestrated Capillaries** | Pores in endothelial cells, intact basal lamina | Renal glomeruli, [[pancreas]], intestinal villi, choroid plexus, ciliary process, gallbladder |
| **Sinusoids** | Large gaps, discontinuous or absent basal lamina | Liver, [[spleen]], [[lymph nodes]], [[bone marrow]], [[adrenal cortex]], [[parathyroid gland]], hypophysis cerebri |

## Mnemonic for Sinusoid Locations
To easily remember the major locations of highly permeable discontinuous capillaries (sinusoids), use the mnemonic **SliME**:
* **S** - Spleen
* **Li** - Liver
* **M** - Marrow (Bone marrow)
* **E** - [[Endocrine glands]] (e.g., adrenal cortex, hypophysis cerebri, parathyroid gland)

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
