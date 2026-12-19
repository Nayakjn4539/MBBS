---
status: pending
tags: []
subject: Pathology
topic: Oral Cavity
up: 551
---

# Leukoplakia   (Concept chapter Oral cavity)

### Definition and Clinical Significance
According to the [[World Health Organization#World Health Organization|World Health Organization]] (WHO), [[leukoplakia]] is clinically defined as a white patch or plaque on the oral mucosa exceeding 5 mm in diameter that cannot be rubbed off (scraped away) and cannot be characterized clinically or pathologically as any other diagnosable disease. 

*   **Pathological perspective:** For a pathologist, the term is reserved for an epithelial thickening that ranges from completely benign to atypical and premalignant cellular changes.
*   **Malignant Potential:** It is strongly considered a precancerous lesion. Approximately 5–25% of these lesions are premalignant. Therefore, until proved otherwise by histological evaluation, all leukoplakic patches must be considered precancerous and are often biopsied to rule out carcinoma.

### Differential Diagnosis of White Oral Lesions
Because leukoplakia is essentially a diagnosis of exclusion, it must be clinically and pathologically differentiated from other white lesions in the oral cavity.

**Mnemonic to remember the differential diagnosis:** **C-H-A-L-K**
*   **C** – [[Candida Albicans|Candida]] (Oral thrush: distinct because it *can* be easily scraped away)
*   **H** – [[Leukoplakia#Hairy Leukoplakia|Hairy leukoplakia]] (EBV-associated, seen in immunocompromised patients, non-premalignant)
*   **A** – Autoimmune conditions ([[Systemic Lupus Erythematosus|Lupus erythematosus]], Oral lichen planus)
*   **L** – Leukoedema / Localized reactive epithelial hyperplasias
*   **K** – Keratotic congenital lesions (e.g., White sponge nevus, [[Dyskeratosis congenita]])

| Category | Conditions |
| :--- | :--- |
| **Benign / Reactive** | Reactive epithelial hyperplasias, Fordyce's granules, hairy tongue, leukoedema, white sponge nevus. |
| **Infectious** | [[Candidiasis-Oral\|Oral candidiasis]] (scrapes off easily), [[Syphilis]], Hairy leukoplakia (caused by [[Epstein-Barr virus]]-induced [[squamous cell hyperplasia]]). |
| **Immune / Idiopathic** | Oral lichen planus, Lupus erythematosus, Oral submucous fibrosis. |
| **Malignant** | Invasive [[squamous cell carcinoma]]. |

### Morphological Features

#### Gross (Macroscopic) Pathology
*   **Location:** Lesions are most frequently found on the buccal mucosa (cheek), angles and floor of the mouth, tongue, palate, and gingiva.
*   **Appearance:** They present as white, whitish-yellow, or red-velvety patches that are greater than 5 mm in diameter.
*   **Architecture:** The plaques may be solitary or multiple, well-circumscribed, slightly elevated, smooth, wrinkled, speckled, or nodular.

#### Microscopic (Histological) Pathology
> [!warning] Diagram Alert
> Microscopic comparison of the oral mucosa showing normal stratified squamous epithelium vs. hyperkeratotic leukoplakia vs. dysplastic leukoplakia with nuclear atypia and loss of basal polarity

Microscopic examination reveals a spectrum of changes, broadly divided into two main histologic types:

**1. Hyperkeratotic Type (Without Atypia)**
*   Characterized by an orderly and regular hyperplasia of the squamous epithelium.
*   Shows prominent hyperkeratosis (or parakeratosis) on the surface and acanthosis (thickening of the epidermal layer) without any cellular atypia.

**2. Dysplastic Type (With Atypia)**
*   Shows frank features of epithelial dysplasia.
*   **Key cytological features of dysplasia include:**
    *   Irregular stratification of the epithelium.
    *   Focal areas of increased and abnormal mitotic figures.
    *   Nuclear hyperchromatism (darkly staining nuclei) and cellular pleomorphism (variation in size and shape).
    *   Loss of basal cell polarity.
    *   Individual cell keratinization (dyskeratosis).
*   **Stromal changes:** The underlying subepithelial tissues (lamina propria) generally exhibit a chronic inflammatory infiltrate primarily composed of [[lymphocytes]] and plasma cells.

### Clinical Progression and High-Risk Variants

*   **Reversibility vs. Progression:** Mild dysplasia has the potential to revert to normal tissue if the offending etiologic factor (such as tobacco or physical irritation) is removed. However, severe dysplasia indicates a high likelihood of progression into invasive squamous cell carcinoma.
*   **Carcinoma in Situ:** If the dysplastic changes are extensive enough to involve the entire thickness of the epithelium (without breaching the basement membrane), the lesion is designated as carcinoma in situ.
*   **Erythroplakia (Erythroplasia):** 
    *   Represents a red, velvety, granular, or nodular patch that often presents with superficial erosions (epidermal thickening is unusual).
    *   It is considered a vascularized form of leukoplakia with highly marked epithelial atypia. 
    *   **Clinical Pearl:** [[Erythroplakia]] carries a significantly higher risk of developing into a malignancy compared to standard white leukoplakia and is highly suggestive of underlying squamous cell dysplasia.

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
