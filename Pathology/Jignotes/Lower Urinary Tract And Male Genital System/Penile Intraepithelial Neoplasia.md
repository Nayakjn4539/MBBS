---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 753
---

# Penile Intraepithelial Neoplasia

### Penile Intraepithelial Neoplasia (PeIN)

Penile Intraepithelial Neoplasia refers to a group of precancerous, carcinoma in situ lesions of the male genitalia. These lesions exhibit cytological changes characteristic of malignancy that are strictly confined to the epithelial layers, with absolutely **no evidence of invasion** through the basement membrane. 

#### Pathogenesis and Aetiology
*   **Strong Association:** Infection with high-risk [[Human Papilloma Virus|Human papillomavirus]] (HPV), predominantly **HPV type 16**, is strongly implicated in the pathogenesis of these lesions.
*   **Risk Factors:** Lack of circumcision, poor hygiene (accumulation of smegma), smoking, and immunosuppression.

---

### Clinical Variants of Penile Intraepithelial Neoplasia

There are three distinct clinical variants that display identical histological features of carcinoma in situ but differ significantly in their clinical presentation, anatomical location, and biological behavior. 

**Mnemonic to remember the variants:** 
**B-E-B** 
*   **B**owen's disease = **B**ody of penis (shaft), **B**ig white plaque.
*   **E**rythroplasia of Queyrat = **E**rythematous (red), on the glans.
*   **B**owenoid papulosis = **B**enign behavior (usually regresses), **B**unch of papules.

#### Comparison of the Three Clinical Variants

| Feature | Bowen's disease | Erythroplasia of Queyrat | Bowenoid papulosis |
| :--- | :--- | :--- | :--- |
| **Age Group** | Older males (>50 years) | Older males (>50 years) | Younger, sexually active males |
| **Typical Location** | Shaft of penis and scrotum | Glans penis and prepuce (inner aspect) | Shaft of penis |
| **Gross Appearance** | Solitary, thickened, opaque, grey-white plaque | Solitary, shiny, red, velvety plaque | Multiple, small, reddish-brown pigmented papules |
| **HPV Association** | High-risk HPV type 16 | High-risk HPV type 16 | High-risk HPV type 16 |
| **Malignant Potential** | High risk (~10%) of progression to invasive squamous cell carcinoma | High risk (~10%) of progression to invasive squamous cell carcinoma | Rarely progresses to invasive carcinoma; often regresses spontaneously |

---

### Microscopic Features (Histopathology)

Despite their distinct macroscopic appearances, all three variants of Penile Intraepithelial Neoplasia share identical microscopic features of carcinoma in situ.

*   **Epithelial Changes:**
    *   **Full-thickness dysplasia:** The normal maturation sequence of the squamous epithelium is completely lost.
    *   The entire thickness of the epithelium is replaced by atypical, dysplastic squamous cells.
*   **Cellular Atypia:**
    *   Cells exhibit marked pleomorphism (variation in size and shape).
    *   Nuclei are large and deeply basophilic (**hyperchromasia**).
    *   Increased nucleocytoplasmic ratio (N:C ratio).
    *   Prominent nucleoli may be visible.
*   **Mitotic Activity:**
    *   Numerous mitotic figures are present.
    *   Characteristically, atypical mitoses are observed well above the basal layer (throughout all layers of the [[epidermis]]).
*   **Key Diagnostic Feature:** 
    *   The basement membrane is **intact**. There is absolutely no invasion of atypical cells into the underlying subepithelial stroma or dermis.
    *   The underlying connective tissue frequently shows a chronic inflammatory infiltrate (predominantly [[lymphocytes]] and plasma cells).

> [!warning] Diagram Alert
> Microscopic illustration comparing normal stratified squamous epithelium, full-thickness dysplasia in Penile Intraepithelial Neoplasia showing an intact basement membrane, and invasive squamous cell carcinoma where malignant cells are breaching the basement membrane into the stroma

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
