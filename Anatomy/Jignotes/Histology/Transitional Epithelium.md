---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 54
---

# Transitional Epithelium

Transitional epithelium, also widely known as urothelium, is a specialized type of [[stratified epithelium]] designed to withstand high degrees of stretch and chemical toxicity. It lines the majority of the urinary tract and is distinctly characterized by its unique ability to alter its morphological appearance depending on the degree of distension of the organ it lines. 

### Microscopic Structure and Layers
The epithelium rests on a [[basement membrane]] supported by an underlying connective tissue layer called the lamina propria. It typically consists of three distinct cellular zones:

*   **Basal layer:** Formed by a single layer of small, cuboidal or short columnar cells resting directly on the basal lamina. 
*   **Middle layer:** Composed of several layers of pear-shaped or polygonal cells.
*   **Superficial layer:** Consists of large, highly specialized dome-shaped cells or **umbrella cells**. 
    *   These surface cells frequently exhibit binucleation (two nuclei within a single cell).
    *   The apical surface of these cells contains a thickened, highly eosinophilic glycocalyx composed of rigid intramembranous plaques.

> [!warning] Diagram Alert
> diagram illustrating the multi-layered structure of transitional epithelium showing basal cuboidal cells, middle pear-shaped cells, and superficial binucleated dome-shaped umbrella cells

### Dynamics of Stretching (The "Transition")
The hallmark of transitional epithelium is its structural adaptability during organ distension, such as when the [[urinary bladder]] fills with urine:

*   **Relaxed State (Empty Bladder):** The epithelium appears very thick, typically comprising **5 to 6 cell layers**. The superficial cells are large and clearly dome-shaped, bulging prominently into the lumen. The mucosal surface is usually thrown into folds.
*   **Stretched State (Distended Bladder):** As the organ fills, the epithelium stretches smoothly without losing its structural integrity. It thins out significantly, appearing only **2 to 3 cell layers** thick. The superficial dome-shaped cells become highly flattened and squamous-like, allowing for maximum volumetric expansion.

| Histological Feature | Relaxed/Empty State | Distended/Stretched State |
| :--- | :--- | :--- |
| **Epithelial Thickness** | Thick (5-6 layers) | Thin (2-3 layers) |
| **Superficial Cells** | Large, bulging, dome-shaped / umbrella cells | Flattened, squamous-like cells |
| **Mucosal Surface** | Thrown into prominent folds | Folds disappear, surface becomes smooth |
| **Intramembranous Plaques** | Partially internalized at hinge regions | Re-emerge on the surface to accommodate stretch |

### Specific Apical Modifications
The superficial umbrella cells contain specialized areas of thickened plasma membrane known as intramembranous plaques.
*   These plaques are rigid structures composed of [[glycoproteins]] that stiffen the cell membrane.
*   The stiff plaques are separated by flexible, narrow bands of normal plasma membrane called *hinge regions*.
*   When the epithelium is relaxed, the hinge regions fold inward like an accordion, partially internalizing the plaques. Upon stretching, the hinges unfold, allowing the plaques to re-emerge and cover a larger surface area without tearing the apical membrane.

### Anatomical Locations
To easily remember the locations of urothelium, use the mnemonic **R-U-B**:
*   **R** - Renal pelvis and minor/major renal calyces.
*   **U** - [[Ureter]] (this epithelium gives the ureteric lumen a characteristic star-shaped appearance in cross-section).
*   **B** - Urinary bladder.
*   The tissue also extends distally to line portions of the [[urethra]], specifically the prostatic urethra in males.

### Key Functions
1.  **Distensibility:** Permits the hollow organs of the urinary tract to expand significantly to accommodate large volumes of urine without tissue damage or rupture.
2.  **Osmotic and Chemical Barrier:** Highly effective at protecting underlying delicate tissues from being corroded by the acidic pH and toxic waste products of urine. The rigid intramembranous plaques combined with tight occluding junctions form an impermeable seal that prevents the diffusion of water and toxic substances across the epithelium.
3.  **Non-absorptive:** The epithelium functions strictly as an isolating protective barrier and is completely non-absorptive in nature.

### Clinical Anatomy & Pathology
*   **Transitional cell carcinoma (Urothelial carcinoma):** The transitional epithelium can undergo malignant transformation, making it a highly common source of urinary tract cancers, particularly originating in the urinary bladder and the ureter.
*   Because the urothelium acts as a barrier, it is constantly exposed to concentrated urinary carcinogens (e.g., from cigarette smoking or specific industrial aromatic amines), predisposing these cells to dysplastic and neoplastic changes.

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
