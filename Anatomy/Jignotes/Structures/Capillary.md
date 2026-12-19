---
status: pending
tags: []
subject: Anatomy
topic: Structures
up: 38
---

# Capillary

### Capillaries: Structure and Function

Capillaries form a vast and complex microscopic network of [[blood vessels]] that connect arterioles to venules within tissues. They serve as the principal site for the exchange of nutrients, oxygen, carbon dioxide, and metabolic waste products between the [[blood]] and surrounding tissues. The human body contains approximately 50,000 miles of capillaries.

#### Basic Microscopic Structure
*   **Diameter:** The average diameter of a capillary is about 8 µm (ranging from 4–10 µm). In some regions, the capillary lumen is narrower than the 7.2 µm diameter of red blood cells (RBCs), forcing the RBCs to fold upon themselves to pass through.
*   **Vascular Wall:** Unlike larger vessels, capillaries completely lack a tunica media and a tunica adventitia.
*   **Composition:** The wall is composed solely of a single layer of endothelial cells ([[simple squamous epithelium]]) resting on a basal lamina.

> [!warning] Diagram Alert
> Cross-section of a capillary showing a single endothelial cell forming the lumen, surrounded by a continuous basal lamina, and an embedded pericyte clasping the outer wall

#### Associated Cells: Pericytes
*   Pericytes are specialized, supporting cells intimately associated with continuous and fenestrated capillaries and postcapillary venules.
*   They lie completely embedded within the basal lamina of the endothelium.
*   **Morphology:** They possess a long, oval euchromatic nucleus and extend several long cytoplasmic processes that wrap around and clasp the capillary.
*   **Function & Potential:** Pericytes provide mechanical support and exhibit remarkable plasticity; upon tissue injury, they can differentiate into smooth muscle cells or fibroblasts.

#### Classification of Capillaries
Based on the continuity of the endothelial wall and the basal lamina, capillaries are classified into three distinct morphological types:

**1. Continuous Capillaries**
*   **Structure:** Both the endothelial cells and the basal lamina are completely continuous. 
*   **Transport Mechanism:** The endothelial cells contain abundant pinocytic vesicles that facilitate transcytosis (transepithelial transport). 
*   **Permeability:** Adjacent cells are joined by tight junctions that restrict the passage of large molecules (>10 kDa).
*   **Locations:** Found extensively in [[connective tissue]], [[skeletal muscle]], [[cardiac muscle]], [[skin]], lungs, and the [[central nervous system]] (where they help form the blood-brain barrier).

**2. Fenestrated Capillaries (Visceral Capillaries)**
*   **Structure:** The endothelial cells contain numerous circular pores or fenestrations (70–80 nm in diameter), while the basal lamina remains continuous.
*   **Diaphragms:** Most fenestrations are bridged by an ultrathin, non-membranous [[diaphragm]] (with the notable exception of the renal glomeruli, which lack diaphragms).
*   **Permeability:** Designed for rapid exchange of fluid and macromolecules.

> **Mnemonic for Fenestrated Capillary Locations: "PRICE"**
> *   **P**ancreas
> *   **R**enal glomeruli
> *   **I**ntestinal villi
> *   **C**horoid plexus / **C**iliary process of the eye
> *   **E**ndocrine glands / **E**xtra-biliary (gallbladder)

**3. Sinusoids (Discontinuous Capillaries)**
*   **Structure:** Exhibit a much wider (up to 30 µm) and highly irregular lumen. 
*   **Endothelium & Basal Lamina:** Feature large, irregular gaps/slits between endothelial cells (without diaphragms) and a completely discontinuous or absent basal lamina.
*   **Hemodynamics:** The wide, irregular shape promotes sluggish blood flow, allowing maximal time for the exchange of large proteins, macromolecules, and even whole cells.
*   **Specialized Cells:** The sinusoidal wall often houses specialized [[macrophages]]. In the [[liver]], these include phagocytic [[Kupffer cells]] and Vitamin A-storing Ito cells (hepatic stellate cells). In the [[spleen]], the endothelial cells take a unique elongated form known as Stave cells.

> **Mnemonic for Sinusoid Locations: "BELLS"**
> *   **B**one marrow
> *   **E**ndocrine glands ([[adrenal cortex]], hypophysis cerebri, [[parathyroid gland]])
> *   **L**iver
> *   **L**ymph nodes
> *   **S**pleen

#### Comparison Table: Types of Capillaries

| Feature | Continuous Capillaries | Fenestrated Capillaries | [[Sinusoids]] (Discontinuous) |
| :--- | :--- | :--- | :--- |
| **Endothelium** | Continuous, lacking pores | Fenestrated (pores 70-80 nm) | Discontinuous, large slits/gaps |
| **Basal Lamina** | Continuous | Continuous | Discontinuous or absent |
| **Transport** | Pinocytic vesicles / Transcytosis | Pores (often with diaphragms) | Open gaps allow direct passage of cells/proteins |
| **Lumen Size** | Narrow (approx. 8 µm) | Narrow | Wide and irregular (up to 30 µm) |

#### The Microcirculatory Unit (Capillary Bed)
*   **Flow Pathway:** Blood typically flows from a terminal arteriole into a metarteriole (which has a discontinuous layer of vascular smooth muscle), through the capillary network, and finally drains into a collecting venule.
*   **Regulation:** Precapillary sphincters (rings of [[smooth muscle]] at the origin of true capillaries) regulate the amount of blood entering the capillary bed based on local tissue demands.
*   **Arteriovenous Anastomosis (AV Shunt):** In certain regions (e.g., fingertips, nose, lips, erectile tissue), blood can entirely bypass the capillaries by flowing directly from an arteriole to a venule via an AV shunt, heavily involved in [[thermoregulation]].

> [!warning] Diagram Alert
> Flowchart demonstrating the microcirculation pathway: Terminal Arteriole -> Metarteriole (with precapillary sphincters) -> Capillary Bed -> Postcapillary Venule, alongside a direct Arteriovenous Shunt bypassing the bed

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
