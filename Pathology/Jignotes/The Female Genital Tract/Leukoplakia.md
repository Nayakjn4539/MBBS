---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 786
---

# Leukoplakia

### Definition and Overview

Leukoplakia is defined by the [[World Health Organization#World Health Organization|World Health Organization]] as a white patch or plaque on the oral mucosa that cannot be scraped off and cannot be characterized clinically or pathologically as any other disease entity. 

*   It is essentially a clinical term of exclusion. 
*   It is considered a **precancerous lesion**, as approximately 5–25% of these lesions are premalignant. 
*   Until proven otherwise by histological evaluation, all leukoplakic patches must be viewed with high suspicion for malignancy.

### Common Sites of Involvement
These lesions can appear anywhere in the oral cavity but are most frequently located on:
*   Buccal mucosa (cheek)
*   Angles and floor of the mouth
*   Ventral surface of the [[tongue]]
*   Palate
*   Gingiva

### Morphologic Features

#### Gross Pathology
*   Appears as a white, whitish-yellow, or grey patch.
*   Must exceed **5 mm in diameter**.
*   The lesions can be solitary or multiple.
*   The surface texture is highly variable: it can be smooth, wrinkled, speckled, or distinctly nodular.
*   The borders are usually well-circumscribed but can be slightly elevated.

#### Microscopic Pathology
From a pathologist's perspective, leukoplakia represents epithelial thickening that ranges from completely benign reactive changes to severe atypia. The microscopic appearance is broadly classified into two types:

**1. Hyperkeratotic Type (Without Atypia)**
*   Characterized by an orderly and regular [[hyperplasia]] of the squamous epithelium.
*   Prominent hyperkeratosis (thickened stratum corneum) and/or acanthosis (thickened stratum spinosum).
*   No evidence of cellular atypia or malignant transformation.

**2. Dysplastic Type**
*   Shows distinct features of epithelial dysplasia which include:
    *   Irregular stratification of the epithelium.
    *   Focal areas of increased and abnormal mitotic figures.
    *   Hyperchromatism (dark-staining nuclei) and cellular pleomorphism (variation in size and shape).
    *   Loss of basal cell polarity.
    *   Individual cell keratinization (dyskeratosis).
*   The underlying subepithelial tissue typically contains a chronic inflammatory infiltrate composed primarily of [[lymphocytes]] and plasma cells.
*   **Progression:** Mild dysplasia may revert to normal if the offending etiologic factor (e.g., tobacco) is removed. Severe dysplasia has a high risk of progressing to invasive carcinoma. If the dysplastic changes involve the entire thickness of the epithelium, it is termed carcinoma in situ.

> [!warning] Diagram Alert
> microscopic features contrasting hyperkeratotic leukoplakia and dysplastic leukoplakia showing cellular atypia

### Important Clinical Variants and Related Lesions

#### Erythroplakia
*   Represents a red, velvety, granular, or nodular patch that cannot be clinically categorized.
*   Unlike leukoplakia, [[erythroplakia]] represents highly vascularized tissue and almost always presents with superficial erosions; epidermal thickening is unusual.
*   **Clinical Significance:** It carries a much higher risk of [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|malignant transformation]] than leukoplakia and is highly suggestive of severe squamous cell dysplasia or carcinoma.

#### Hairy Leukoplakia
*   A specific entity that presents as a white, rough ("hairy") patch, classically arising on the lateral border of the tongue.
*   Seen almost exclusively in immunocompromised individuals, especially those with [[acquired immunodeficiency syndrome]] (AIDS).
*   Triggered by [[Epstein-Barr virus]] (EBV) which induces [[squamous cell hyperplasia]].
*   **Key Distinction:** Unlike classic leukoplakia, hairy leukoplakia is **not pre-malignant**.

### Differential Diagnosis of White Oral Lesions

When evaluating a white patch in the oral cavity, a systematic exclusion of other conditions must be performed. 

**Mnemonic to remember white oral lesions:** **CLASS**
*   **C** - [[Candidiasis]] (Thrush)
*   **L** - [[Lichen planus]] / Leukoplakia
*   **A** - Autoimmune conditions (e.g., [[Systemic Lupus Erythematosus|Lupus erythematosus]])
*   **S** - [[Syphilis]] (mucous patches)
*   **S** - Submucous fibrosis / Sponge nevus (Congenital)

| Condition | Key Differentiating Features |
| :--- | :--- |
| **Leukoplakia** | Cannot be scraped off; highly variable histology (benign to malignant). Pre-malignant. |
| **[[Candidiasis-Oral\|Oral candidiasis]] (Thrush)** | White deposit that is **easily scraped away**, leaving an erythematous bleeding base. Usually seen in immunocompromised states. |
| **Hairy leukoplakia** | Found on lateral tongue borders; rough/hairy texture; EBV-induced; occurs in severe immunosuppression; **not pre-malignant**. |
| **Oral lichen planus** | Often bilateral, presenting with white, lacy, reticular lines (Wickham striae); associated with T-cell mediated autoimmune destruction. |
| **Congenital Lesions** | Examples include White sponge nevus or [[dyskeratosis congenita]]; present from an early age; familial history usually present. |

### Laboratory Diagnosis and Management Protocol
1.  **Examine:** Attempt to scrape the lesion. If it scrapes off, suspect oral candidiasis.
2.  **Investigate:** Identify sources of chronic irritation, tobacco use, or systemic immunosuppression.
3.  **Biopsy:** Since 5–25% of leukoplakia lesions and a vast majority of erythroplakia lesions hide underlying dysplasia or [[squamous cell carcinoma]], a tissue biopsy is mandatory to definitively rule out carcinoma.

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
