---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 740
---

# Malakoplakia 

**Malakoplakia** is a rare, acquired inflammatory condition that most frequently involves the **[[urinary bladder]]**, though it can also manifest in the ureters, **[[kidney]]**, testis, **prostate**, and occasionally in the gastrointestinal tract. 

### Pathogenesis and Etiology
*   **Defective Phagocytosis:** The exact etiology remains unknown, but it is widely believed to result from the persistence of **[[chronic inflammation]]** coupled with a defective phagocytic process by **[[macrophages]]**. The macrophages can engulf but fail to completely digest bacterial products. 
*   **Patient Profile:** It occurs with a notably higher frequency in **immunosuppressed patients** and **transplant recipients**.

> [!warning] Diagram Alert
> gross appearance of yellowish plaques on bladder mucosa and microscopic view of foamy macrophages containing laminated Michaelis-Gutmann bodies

### Morphological Features

The diagnosis of **Malakoplakia** relies heavily on its distinct macroscopic and microscopic appearance.

#### Gross (Macroscopic) Features
*   Presents as soft, flat, slightly raised **plaques**.
*   Color ranges from yellowish to yellowish-white.
*   The lesions typically measure between 0.5 to 5 cm in diameter and are situated on the mucosal surface of the affected organ.

#### Microscopic Features
*   **Cellular Infiltrate:** The lesion is characterized by a massive accumulation of **foamy macrophages**. 
*   **Additional Cells:** Occasional **multinucleate giant cells** and **[[lymphocytes]]** are interspersed within the infiltrate.
*   **Cytoplasmic Staining:** The macrophages possess a granular **PAS-positive cytoplasm**.
*   **Pathognomonic Hallmark:** The presence of **Michaelis-Gutmann bodies**. These are characteristic, basophilic, cytoplasmic laminated concretions composed of **calcium phosphate**.

### Summary of Pathological Findings

| Feature Category | Description |
| :--- | :--- |
| **Common Sites** | **Urinary bladder** (most common), ureters, **kidney**, testis, **prostate** |
| **Gross Appearance** | Soft, flat, yellowish-white mucosal **plaques** (0.5 - 5 cm) |
| **Dominant Cells** | **Foamy macrophages** with occasional **multinucleate giant cells** |
| **Special Stains** | Macrophage cytoplasm is **PAS-positive** |
| **Diagnostic Inclusion** | **Michaelis-Gutmann bodies** (calcified, laminated, basophilic concretions) |

### Mnemonic for Malakoplakia

To remember the key exam-ready points for **Malakoplakia**, use the mnemonic **P-L-A-Q-U-E-S**:
*   **P** - **PAS-positive cytoplasm** in macrophages 
*   **L** - **Lymphocytes** and chronic inflammatory cells present
*   **A** - **Abnormal phagocytosis** (defective macrophage digestion)
*   **Q** - **Quite rare**, but favors the urinary bladder
*   **U** - **Underactive immunity** (immunosuppressed/transplant patients)
*   **E** - **Enlarged foamy macrophages** dominant in microscopy
*   **S** - **Stones/Concretions** known as **Michaelis-Gutmann bodies** (calcium phosphate)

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
