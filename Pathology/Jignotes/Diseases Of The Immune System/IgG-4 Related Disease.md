---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 162
---

# IgG-4 Related Disease

### Definition and Overview
IgG4-Related Disease (IgG4-RD) is a newly identified, immune-mediated fibroinflammatory disorder that can affect virtually any organ system. It is characterized by tissue infiltrates that are densely populated by IgG4 antibody-producing plasma cells and [[T lymphocytes]], accompanied by a characteristic pattern of storiform fibrosis and obliterative phlebitis. 

### Epidemiology
*   **Age and Gender:** The disease most frequently affects middle-aged and older men. 

### Pathogenesis
*   The exact pathogenesis of IgG4-Related Disease remains largely unknown. 
*   Although the hallmark of the disease is the pronounced production of IgG4 antibodies within the lesions, it is currently unclear whether the IgG4 molecule itself actively contributes to the tissue damage and pathology, or if it is merely a byproduct of the underlying inflammatory process.

> [!warning] Diagram Alert
> Flowchart illustrating the systemic spread of IgG4-Related Disease from a localized fibroinflammatory response to multiorgan involvement, highlighting the key histological triad

### Clinical Spectrum and Organ Involvement
Historically, many manifestations of IgG4-Related Disease were viewed as isolated, organ-specific conditions. It is now understood that these are part of a single systemic disease spectrum. The condition was initially recognized when extrapancreatic manifestations were discovered in patients suffering from autoimmune pancreatitis. 

The disease can manifest as inflammatory pseudotumors in various locations including the orbit, [[Anantomical development of lungs|lungs]], and kidneys. 

**Classic Eponymous Syndromes Now Classified as IgG4-RD:**

| Affected Organ / System | Classic Disease Name / Manifestation |
| :--- | :--- |
| **Salivary and Lacrimal Glands** | Mikulicz syndrome (enlargement and fibrosis) |
| **Thyroid Gland** | Riedel thyroiditis |
| **Pancreas** | Autoimmune pancreatitis |
| **Retroperitoneum** | Idiopathic retroperitoneal fibrosis |
| **Biliary Tree** | Sclerosing cholangitis |
| **Other Organs Involved** | [[Lymph nodes]], meninges, aorta, prostate, breast, pericardium, and skin |

### Histopathology and Morphology
The morphological diagnosis of IgG4-Related Disease relies on identifying a specific triad of histological features across the affected tissues:
1.  **Dense Lymphoplasmacytic Infiltrate:** Tissues are heavily infiltrated by [[lymphocytes]] (mainly [[T cells]]) and plasma cells. 
2.  **Storiform Fibrosis:** A distinct pattern of [[fibrosis]] characterized by whorls of connective tissue. 
3.  **Obliterative Phlebitis:** Inflammation and subsequent occlusion of venous channels. 

*Special Stains/Immunohistochemistry:*
*   Staining with specific antibodies against IgG4 will reveal large numbers of IgG4-producing plasma cells within the affected tissues, such as the [[lacrimal gland]] or submandibular gland.

### Diagnosis
*   **Tissue Biopsy (Gold Standard):** The definitive diagnosis requires the histopathological demonstration of increased numbers of IgG4-producing plasma cells in the tissue biopsy, alongside the characteristic morphological triad. 
*   **Serology:** While patients frequently present with elevated serum IgG4 concentrations, this finding is *not* strictly required in all cases to make the diagnosis. 

> **Mnemonic for IgG4-Related Disease Features:**
> Remember the acronym **S-P-O-I-L**
> *   **S**toriform fibrosis
> *   **P**lasma cells (IgG4 positive)
> *   **O**bliterative phlebitis
> *   **I**ncreased serum IgG4 (often, but not always)
> *   **L**esions forming pseudotumors in older men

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
---
