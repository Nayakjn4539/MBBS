---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 790
---

# Vulvar Intraepithelial Neoplasia

### Vulvar Intraepithelial Neoplasia (VIN)

[[Vulvar Intraepithelial Neoplasia#Vulvar Intraepithelial Neoplasia|Vulvar Intraepithelial Neoplasia]] (VIN) is a premalignant squamous lesion of the [[vulva]] that can progress to invasive [[squamous cell carcinoma]] if left untreated. It represents a spectrum of dysplastic changes within the squamous epithelium of the female genital tract.

#### Aetiology and Pathogenesis
The development of Vulvar Intraepithelial Neoplasia is strongly linked to viral infections, specifically the [[Human Papilloma Virus|human papillomavirus]] (HPV). 
*   **High-Risk HPV:** HPV 16 is the most frequently implicated serotype in the pathogenesis of VIN and related conditions.
*   **Viral Cytopathic Effect:** The integration of the viral genome into the host cells leads to characteristic morphological alterations and dysregulation of cellular maturation. 
*   **Malignant Potential:** Lesions can progress to invasive malignancy, with specific viral subtypes (e.g., HPV 31, 39, 45) noted for their malignant potential in associated conditions.

#### Histopathology (Microscopic Features)
The microscopic hallmark of VIN is the disruption of normal squamous epithelial architecture, characterized by cellular atypia and viral cytopathic changes.

*   **Hyperkeratosis:** Thickening of the outermost layer (stratum corneum).
*   **Parakeratosis:** Retention of nuclei in the stratum corneum cells.
*   **Acanthosis:** Thickening of the stratum malpighii (stratum spinosum).
*   **Koilocytosis:** The classic viral cytopathic effect of HPV, characterized by vacuolated cells with a clear perinuclear halo and hyperchromatic, wrinkled nuclei.
*   **Anaplastic cells:** The presence of atypical, pleomorphic cells throughout the entire thickness of the epithelium (which defines Carcinoma in situ).
*   **Mitotic figures:** Increased and abnormal mitotic activity extending into the upper layers of the squamous epithelium.

> **Mnemonic:** To remember the classic histological features of VIN, use **H-P-A-K**:
> *   **H**yperkeratosis
> *   **P**arakeratosis
> *   **A**canthosis
> *   **K**oilocytosis

> [!warning] Diagram Alert
> Microscopic cross-section of vulvar epithelium demonstrating hyperkeratosis, parakeratosis, acanthosis, distinct koilocytes, and anaplastic cells with mitotic figures spanning the full epithelial thickness

#### Clinical Entities and Variants
VIN can manifest clinically under specific eponyms and disease patterns, depending on the presentation and biological behavior.

| Clinical Entity | Associated HPV Type | Features & Malignant Potential |
| :--- | :--- | :--- |
| **Bowen's disease** | HPV 16 | Classic manifestation of severe VIN / Carcinoma in situ. Atypical cells involve the full thickness of the epithelium. Associated with malignant potential (HPV 31). |
| **Bowenoid papulosis** | HPV 16 | Presents as multiple pigmented papules. Has malignant potential (associated with HPV 39, 45). |

#### Staging Relevance
In the context of the FIGO Staging system for Carcinoma of the Vulva, the most severe end of the VIN spectrum is distinctly classified:
*   **Stage 0:** Represents Carcinoma in situ (full-thickness Vulvar Intraepithelial Neoplasia without invasion into the underlying stroma).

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
