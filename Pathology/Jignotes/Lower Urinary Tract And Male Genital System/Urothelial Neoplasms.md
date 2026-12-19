---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 746
---
# Urothelial Neoplasms

Urothelial neoplasms, also historically referred to as transitional cell tumours, are the most common primary tumors of the [[urinary bladder]] and the lower urinary tract. They account for approximately 90% of all epithelial tumors of the bladder. 

> [!warning] Diagram Alert
> flowchart showing the classification of urothelial neoplasms into flat and papillary pathways

### Classification of Urothelial Tumors

The classification of these tumors has evolved, aiming to correlate histologic appearance with clinical behavior and malignant potential. 

#### WHO Classification
Modern pathology utilizes a risk-stratified approach to categorize these tumors:
1. **Exophytic papilloma**
2. **Inverted papilloma**
3. **Papillary urothelial neoplasms of low malignant potential (PUNLMP)**
4. **Low-grade papillary urothelial cancers**
5. **High-grade papillary urothelial cancers**
6. **Carcinoma in situ (CIS)**: Also known as flat non-invasive urothelial carcinoma.

#### Mostofi Classification (1960)
An older, yet foundational histologic classification divides epithelial (urothelial) tumors as follows:
*   **Transitional cell tumours (90%)**:
    *   Transitional cell papilloma
    *   Transitional cell carcinoma (Grades I, II, and III)
*   **Carcinoma in situ**
*   **[[Squamous cell carcinoma]] (5%)**
*   **[[Adenocarcinoma]] (Rare)**
*   **Mixed carcinoma (5%)**

---

### Etiology and Risk Factors

A fun mnemonic to remember the high-yield risk factors for bladder cancer is **"SAD"**:
*   **S** - **[[Schistosomiasis]]**: Chronic cystitis caused by this parasite is strongly associated with squamous cell carcinoma of the bladder.
*   **A** - **Amines**: Exposure to industrial chemicals such as 4-Aminobiphenyl and 2-naphthylamine.
*   **D** - **Dyes**: Azo dyes and aniline dyes.
*   *Note: Cigarette smoking is also a major overarching risk factor, though not perfectly fitting the mnemonic!*

---

### Morphological Features 

#### 1. Transitional Cell Papilloma
Although the designation of "papilloma" implies a benign histological appearance, it does not guarantee a completely innocent biological behavior; they can recur and sometimes behave in a malignant manner.
*   **Gross Appearance:** Generally small (less than 2 cm in diameter), presenting as papillary growths with a branching pattern. They can occur singly or as multiple lesions.
*   **Microscopic Appearance:** 
    *   Each papilla features a central fibrovascular stromal core.
    *   The core is covered by normal-looking transitional cells.
    *   The epithelial thickness is normal, typically spanning up to 6-7 cell layers.
    *   The individual cells are uniform in size and shape, lacking cytologic atypia.
    *   Mitoses are completely absent, and the strict basal polarity of the cells is retained.

#### 2. Carcinoma in Situ (CIS)
*   **Microscopic Appearance:** Presents as a flat, non-invasive urothelial carcinoma. The urothelium displays frankly malignant cytology (high-grade atypia) but lacks penetration through the basement membrane.

#### 3. Non-Urothelial Variants
*   **Squamous Cell Carcinoma:** Accounts for ~5% of bladder tumors. Heavily associated with chronic inflammation, particularly from Schistosomiasis.
*   **Adenocarcinoma:** A rare variant. It can arise in association with exstrophy of the bladder (via glandular metaplasia), urachal rests, periurethral/periprostatic glands, or [[cystitis cystica]]. Characterized by tubular and glandular patterns, occasionally with prominent mucus production.

---

### Laboratory Diagnosis: Urinary Cytology

Urinary cytology is a rapid, inexpensive, and highly reliable adjunct to cystoscopy for screening cancer of the lower urinary tract. It is exceptionally valuable for detecting malignant lesions that are difficult to visualize or completely invisible during cystoscopic examination.

| Specimen Type | Key Characteristics & Collection Protocols |
| :--- | :--- |
| **Voided urine specimen** | Specimen of choice for screening patients with symptoms like hematuria. Must be collected 3–4 hours after the last micturition. *First morning samples are avoided* because prolonged stagnation causes extensive cellular degeneration. Needs immediate processing. |
| **Catheterized urine specimen** | Yields better cellularity with fewer degenerative changes. Highly useful for the follow-up of patients with known neoplastic lesions of the lower urinary tract. |
| **Bladder wash / Brush cytology** | Indicated for suspected urothelial neoplasm or surveillance. Provides excellent cellularity and superior preservation of cytological details. |

*Note: For processing, if a urine sample contains fleshy tissue, a cell block preparation is highly recommended to study the micro-architecture of the fragments.*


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
