---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 146
---

# Cerebral Cortex Histology

### Overview of the Cerebral Cortex
The Cerebral Cortex is the outermost layer of the cerebrum, composed primarily of gray matter. It is covered superficially by the pia mater, which carries capillaries to the gray matter. Deep to the cerebral cortex lies the white matter, composed of myelinated nerve fibers, [[neuroglial cells]], and nerve cell processes. 

The cerebral cortex is characterized as a heterotypical cortex, meaning its histological structure and cellular density vary across different functional regions.

> [!warning] Diagram Alert
> transverse section of the cerebral cortex showing the six histological layers and their resident cells

---

### Neurons of the Cerebral Cortex
The gray matter of the cerebral cortex contains a variety of neurons, supporting neuroglia (such as astrocytes, oligodendrocytes, and microglia), and blood vessels. The neurons are broadly categorized into the following types:

*   **Pyramidal cells:** Flask- or triangular-shaped neurons with their apex directed toward the cortical surface and a basal axon extending downward. The size varies by layer; the largest are the Betz cells found in the motor cortex.
*   **Stellate cells / Granule cells:** Small, star-shaped, multi-polar neurons that are densely packed in the sensory areas.
*   **Fusiform cells:** Spindle-shaped neurons positioned perpendicularly to the cortical surface. Their dendrites extend from both ends, while the axon emerges from the center. They are mostly confined to the deepest cortical layer.
*   **Horizontal cells of Cajal:** Small, fusiform, horizontally oriented cells present in the most superficial layer of the cortex. Their axons run parallel to the surface and make contact with the dendrites of pyramidal cells.
*   **Cells of Martinotti:** Small, multipolar cells found throughout the cortical layers. They possess short dendrites, but their axons are directed superficially toward the pial surface.

---

### The Six Layers of the Cerebral Cortex (Isocortex/Neocortex)
The neurons of the cerebral cortex are arranged into six distinct horizontal layers from superficial (just beneath the pia mater) to deep (adjacent to the white matter).

> **Mnemonic to remember the 6 layers from superficial to deep:**
> **M**aking **E**xams **E**asy **I**s **I**mportant for **M**edicos
> *   **M**olecular
> *   **E**xternal Granular
> *   **E**xternal Pyramidal
> *   **I**nternal Granular
> *   **I**nternal Pyramidal
> *   **M**ultiform

#### 1. Molecular Layer (Plexiform Layer)
*   **Position:** Most superficial layer, situated immediately beneath the pia mater.
*   **Composition:** Primarily consists of nerve fibers (axons and dendrites) from underlying cells, a few capillaries, and scattered neuroglial cells. 
*   **Resident Neurons:** Contains occasional horizontal cells of Cajal.

#### 2. External Granular Layer (Small Pyramidal Cell Layer)
*   **Composition:** Densely packed with small stellate cells (granule cells) and small pyramidal cells.

#### 3. External Pyramidal Layer (Medium Pyramidal Cell Layer)
*   **Composition:** Predominantly composed of medium-sized pyramidal cells, alongside a few stellate cells and cells of Martinotti.
*   **Function:** Axons of these pyramidal cells largely form the association and commissural fibers of the cerebral white matter.

#### 4. Internal Granular Layer
*   **Composition:** Characterized by closely packed small stellate cells (granule cells).
*   **Fibers:** Contains a dense horizontal band of nerve fibers known as the **Outer band of Baillarger**.

#### 5. Internal Pyramidal Layer (Ganglionic Layer)
*   **Composition:** Contains numerous large pyramidal cells. In the motor cortex (precentral gyrus), these are exceptionally large and are termed giant pyramidal cells or **Betz cells**.
*   **Fibers:** The nerve fibers in this layer are arranged horizontally to form the **Inner band of Baillarger**.
*   **Other cells:** Also contains a few stellate cells, cells of Martinotti, and fusiform cells.

#### 6. Multiform Layer (Polymorphic Cell Layer)
*   **Position:** Deepest layer, lying directly adjacent to the cerebral white matter.
*   **Composition:** Consists mainly of spindle-shaped fusiform cells, mixed with a few stellate cells and cells of Martinotti.

---

### Summary Table: Histological Layers of the Cerebral Cortex

| Layer | Name | Distinguishing Cell Types & Features |
| :--- | :--- | :--- |
| **I** | **Molecular (Plexiform) Layer** | Few cells; predominantly fibers, horizontal cells of Cajal, and neuroglia. |
| **II** | **External Granular Layer** | Small pyramidal cells and stellate cells. |
| **III** | **External Pyramidal Layer** | Medium-sized pyramidal cells and cells of Martinotti. |
| **IV** | **Internal Granular Layer** | Densely packed stellate cells; contains the Outer band of Baillarger. |
| **V** | **Internal Pyramidal (Ganglionic) Layer** | Large pyramidal cells (including Betz cells in motor area); contains the Inner band of Baillarger. |
| **VI** | **Multiform (Polymorphic) Layer** | Predominantly fusiform cells; adjacent to the white matter. |

---

### Regional Variations of the Cerebral Cortex
The six-layered structure is typical of the neocortex, but local variations reflect specialized functions (heterotypical cortex). 

*   **Agranular Cortex:** Found in the primary motor areas (e.g., precentral gyrus, Area 4). The granular layers (II and IV) are poorly developed or absent, while the pyramidal layers (III and V) are highly prominent and contain the giant Betz cells.
*   **Granular Cortex:** Found in primary sensory areas (e.g., postcentral gyrus, visual, and auditory cortices). It is characterized by highly developed granular layers (II and IV) with tightly packed stellate cells, while the pyramidal layers are less defined.
*   **Stria of Gennari:** A macroscopic, highly prominent external band of Baillarger specifically localized to the primary visual cortex (in the [[occipital lobe]]). Because of this distinct band, the visual cortex is often referred to as the striate cortex.

---

### Clinical & Applied Pathological Anatomy
*   **Huntington Disease:** An autosomal dominant disorder characterized by the progressive loss of striatal neurons from the cerebral cortex and the [[putamen]].
*   **Ganglioglioma:** A rare, slow-growing central nervous system tumor frequently affecting the [[temporal lobe]]. Histologically, it presents with a mixed population of neoplastic astrocytes and abnormal ganglion cells.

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
