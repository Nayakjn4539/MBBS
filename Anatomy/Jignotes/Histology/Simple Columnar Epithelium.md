---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 48
---

# Simple Columnar Epithelium

### Features of Simple Columnar Epithelium

Simple columnar epithelium is composed of a single layer of columnar cells that have a greater height than their width. This distinct structure supports various physiological roles, primarily focused on intensive absorption and secretion. 

*   **Cell Shape and Organization**: The cells appear cylindrical or tall in vertical sections, while they take on a polygonal shape when sectioned horizontally. 
*   **Cytoplasmic Properties**: These cells possess abundant cytoplasm because they house complex machinery for the synthesis and storage of metabolites. 
*   **Nucleus**: The nuclei are typically oval or elongated and are uniformly aligned in the basal region of the cells. They are lightly stained and often exhibit one or two nucleoli, highlighting their active role in protein synthesis. 
*   **Basal Attachment**: All cells rest uniformly on a supportive basal lamina. 

> [!warning] Diagram Alert
> tall columnar epithelial cells resting on a basement membrane featuring basal oval nuclei and apical surface modifications like cilia and microvilli

### Staining Characteristics 

The staining profile of simple columnar epithelium reflects the rich presence of specific organelles localized in different cellular regions:
*   **Basal Basophilia**: The basal portion of the cells stains purple/violet with hematoxylin due to a high concentration of rough endoplasmic reticulum.
*   **Apical Eosinophilia**: The apical region stains pink with eosin, driven by the presence of a well-developed [[Golgi apparatus]] and numerous secretory granules.
*   **Foamy Appearance**: In mucus-secreting modifications (such as [[goblet cells]]), the storage of [[carbohydrates]] (like mucus or [[glycogen]]) and [[lipids]] gets washed out during standard histological preparation, leaving the [[cytoplasm]] looking empty or foamy.

### Surface Modifications

To adapt to specific organ functions, the apical (luminal) surface of these cells frequently exhibits structural modifications:
1.  **[[Microvilli]]**: Finger-like projections that drastically increase the absorptive surface area. When these are organized in a highly regular pattern (e.g., in the small intestine), they form a striated border; when they are irregularly arranged, they form a brush border.
2.  **Cilia**: Motile, hair-like extensions found on a simple ciliated columnar epithelium. They beat rhythmically to propel fluids or particles across the epithelial surface.
3.  **Stereocilia**: Exceptionally long, non-motile microvilli specialized for increasing surface area, famously found in the [[epididymis]].

### Anatomical Locations 

The distribution of simple columnar epithelium is divided based on the presence or absence of cilia:

| Epithelium Type | Primary Anatomical Locations |
| :--- | :--- |
| **Non-Ciliated Simple Columnar** | [[Stomach]], small intestine, large intestine, gallbladder, and the [[uterus]]. |
| **Ciliated Simple Columnar** | [[Fallopian tube]] (uterine tube), central canal of the [[spinal cord]], ventricles of the brain, efferent ductules of the [[testis]], [[middle ear]], and the [[Eustachian tube]] (auditory tube). |

> **Mnemonic for Locations!**
> *   For **Ciliated** Columnar Epithelium, remember **FEVER**:
>     **F**allopian tube, **E**ustachian tube, **V**entricles (brain), **E**fferent ductules, **R**espiratory tract (some parts) & spinal cord.
> *   For **Non-Ciliated** Columnar Epithelium, remember **SIGU**:
>     **S**tomach, **I**ntestine, **G**allbladder, **U**terus.

### Core Functions

*   **Secretion**: Actively secretes digestive enzymes and protective mucus, playing a major role in the stomach and intestine.
*   **Absorption**: Maximizes the uptake of nutrients and fluids, heavily relying on microvilli in organs like the small intestine and gallbladder.
*   **Propulsion**: The coordinated ciliary beating transports the ova through the Fallopian tube, and moves mucus or [[cerebrospinal fluid]] in the respiratory spaces and central nervous system cavities.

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
