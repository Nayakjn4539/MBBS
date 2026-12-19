---
status: pending
tags: []
subject: Gynaecology
topic: Vulval And Vaginal Carcinoma
up: 307
---

# Rodent ulcer - vulva

# Rodent Ulcer (Basal Cell Carcinoma of the Vulva)

### Introduction and Definition
**Rodent ulcer** is the clinical descriptive term often applied to **[[Basal Cell Carcinoma]] (BCC)** of the [[vulva]]. It is a locally aggressive, slow-growing skin malignancy arising from the basal cells of the epidermis or hair follicles.
*   **Incidence:** It is a rare tumor, accounting for approximately **2%** of all vulvar malignancies.
*   **Demographics:** Primarily affects **postmenopausal** white women.

### Etiology and Associations
Unlike squamous cell carcinoma of the vulva, BCC is generally **not** associated with [[Human Papilloma Virus|Human Papillomavirus]] (HPV) infection.
*   **Associations:** There is a high incidence of antecedent or concomitant malignancies elsewhere in the body (e.g., other skin cancers, breast, colon). In a series of 28 women, 10 had other basal cell carcinomas and 10 had other primary malignancies.
*   **Pathogenesis:** It typically arises de novo from the hair-bearing skin of the vulva.

### Clinical Features
The lesion is often present for a prolonged period before diagnosis due to the nonspecific nature of symptoms and slow growth.

**Symptoms:**
*   **Pruritus** (Most common).
*   Soreness and irritation.
*   Bleeding (less common).
*   Presence of a lump or mass.

**Signs:**
*   **Location:** Most commonly situated on the **anterior labia majora**.
*   **Size:** Usually smaller than 2 cm in diameter, though giant lesions can occur.
*   **Morphology:**
    *   **Classic "Rodent Ulcer":** An ulcer with **rolled, pearly edges** and a central depression or ulceration.
    *   Nodules or macules.
    *   May be pigmented (confused with melanoma) or non-pigmented.

> [!warning] Diagram Alert
> Illustration of a vulvar lesion on the labia majora showing a central ulceration with raised, beaded/pearly borders characteristic of a rodent ulcer

### Histological Subtypes
While pure BCC is the standard, variants exist that alter prognosis and management:
1.  **Pure Basal Cell Carcinoma:** Typical nests of basaloid cells with peripheral palisading.
2.  **Basosquamous Carcinoma:** About 3–5% of BCCs contain a malignant squamous component. These are **more aggressive** and should be managed as [[Squamous Cell Carcinoma]].
3.  **Adenoid Basal Cell Carcinoma:** Must be differentiated from the more aggressive adenoid cystic carcinoma arising from the Bartholin gland.

### Diagnosis
*   **Biopsy:** A **biopsy** is mandatory for definitive diagnosis.
*   **Differential Diagnosis:**
    *   Squamous Cell Carcinoma
    *   [[Malignant Melanoma]]
    *   Vulvar intraepithelial neoplasia (VIN)
    *   Chronic dermatitis

### Spread and Prognosis
*   **Local Behavior:** It is **locally aggressive** and invasive (hence the term "rodent," implying it gnaws away tissues).
*   **Metastasis:** Metastasis to regional lymph nodes is **rare**.
*   **Recurrence:** The local recurrence rate is approximately **10% to 20%**.

### Management
The primary goal is complete removal of the tumor with clear margins.

**Surgical Management:**
*   **Radical Local Excision (Wide Local Excision):** This is the treatment of choice.
    *   It requires excision of the lesion with a margin of healthy tissue.
    *   **Simple Vulvectomy** may be considered for extensive lesions but is rarely necessary.
*   **Lymphadenectomy:**
    *   Routine inguinal lymphadenectomy is **not** indicated because metastasis is rare.
    *   *Exception:* If the histology reveals **basosquamous carcinoma**, it must be treated aggressively like squamous cell carcinoma, which may include lymph node dissection.

**Follow-up:**
*   Long-term surveillance is required to monitor for local recurrence.
*   Screening for other primary malignancies (skin and internal organs) is recommended due to high association.

### Summary Table: Rodent Ulcer (BCC) vs. Squamous Cell Carcinoma (SCC)

| Feature | Rodent Ulcer (Basal Cell Carcinoma) | Squamous Cell Carcinoma |
| :--- | :--- | :--- |
| **Incidence** | Rare (~2%) | Common (~90%) |
| **Origin** | Basal cells of epidermis/hair follicles | Squamous epithelium |
| **Appearance** | Ulcer with rolled, pearly edges | Cauliflower-like, exophytic, or ulcerative |
| **Location** | Anterior Labia Majora | Labia Majora/Minora |
| **Metastasis** | Rare | Common (via lymphatics) |
| **Treatment** | Radical Local Excision | Radical Vulvectomy/Excision + Lymphadenectomy |

### Mnemonic
**RODENT**
*   **R**olled edges (Classic appearance)
*   **O**lder women (Postmenopausal)
*   **D**oes not metastasize (usually)
*   **E**xcision (Wide Local) is curative
*   **N**odule or Ulcer (Pruritic)
*   **T**wo percent (Incidence among vulvar cancers)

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
