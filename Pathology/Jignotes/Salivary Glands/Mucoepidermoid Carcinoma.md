---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 564
---

# Mucoepidermoid Carcinoma

### Mucoepidermoid Carcinoma (MEC)

Mucoepidermoid carcinoma is the most frequently encountered malignant salivary gland tumour, accounting for the majority of malignancies in both the major and minor salivary glands. 

#### Epidemiology and Aetiology
* **Age Distribution:** The peak incidence occurs in the 3rd to 6th decades of life (30-60 years). Notably, it is also the most common malignant salivary gland tumour affecting children and adolescents.
* **Risk Factors:** It is the most classic example of a radiation-induced malignant tumour, demonstrating a strong association with prior exposure to therapeutic radiation.

#### Topography (Sites of Origin)
* **Major Salivary Glands:** The parotid gland is the most common site overall. It frequently infiltrates and involves the [[facial nerve]].
* **Minor Salivary Glands:** It is the second most common malignancy in the submandibular glands and minor salivary glands (surpassed only by [[adenoid cystic carcinoma]]), with the palate being a highly favoured site.

#### Gross Morphology
* The tumour is usually well-circumscribed but characteristically lacks a true fibrous capsule. 
* Sizes typically range from 1 to 4 cm in diameter.
* The cut surface reflects the histologic grade: low-grade tumours often display visible cystic spaces filled with mucin, whereas high-grade tumours appear as solid, firm, infiltrative masses.

#### Microscopic Features
Histologically, mucoepidermoid carcinoma is composed of a variable combination of four specific cell types:
1. **Mucin-producing cells** (mucous cells)
2. **Squamous cells** (epidermoid cells)
3. **Intermediate cells** (basaloid progenitor cells)
4. **Clear cells**

*Mnemonic to remember the cell types in MEC:* **MICS** 
(**M**ucinous, **I**ntermediate, **C**lear, **S**quamous)

Based on the degree of differentiation, cystic component, and tumour invasiveness, the neoplasm is divided into low, intermediate, and high grades.

| Feature | Low-Grade MEC | High-Grade MEC |
| :--- | :--- | :--- |
| **Architecture** | Predominantly cystic with well-formed cystic spaces. | Predominantly solid growth pattern. |
| **Cellular Composition** | High proportion of mucinous cells and well-differentiated epidermoid cells. | Sheets of atypical epidermoid cells and intermediate cells; scarce mucous cells. |
| **Cytologic Atypia** | Minimal or absent. | Prominent cellular atypia and pleomorphism. |
| **Mitotic Activity** | Rare mitotic figures. | Frequent and atypical mitotic figures. |
| **Border/Invasion** | More circumscribed, pushing borders. | Highly infiltrative with destructive margins. |

> [!warning] Diagram Alert
> Microscopic illustration comparing the cystic, mucin-filled spaces of low-grade MEC versus the solid, anaplastic epidermoid sheets of high-grade MEC

#### Diagnostic Challenges and Special Stains
* High-grade mucoepidermoid carcinomas are notoriously difficult to distinguish from a primary [[squamous cell carcinoma]] (SCC) due to the overwhelming predominance of epidermoid cells and solid growth.
* **Crucial Diagnostic Step:** A positive immunohistochemical staining or special histochemical stain for mucin (e.g., Mucicarmine stain, Alcian blue, or PAS stain) definitively identifies the presence of mucous cells, thereby confirming a high-grade MEC rather than an SCC.

#### Clinical Features, Treatment, and Prognosis
* **Clinical Presentation:** Often presents as a painless, gradually enlarging mass, though high-grade lesions may present with pain or signs of facial nerve palsy due to perineural invasion.
* **Management & Prognosis:** Strategy is heavily dependent on the clinical stage, histologic grade, and location.
    * **Low-Grade (Stages I & II):** Typically treated by surgical excision alone, such as a [[parotidectomy]] with facial nerve preservation, or wide local excision for minor glands. These carry an excellent prognosis.
    * **High-Grade (Stages III & IV):** Aggressive tumours requiring radical excision, which may unavoidably involve sacrificing the facial nerve for tumour eradication. This is often combined with neck dissection (for lymph node metastasis) and postoperative radiation therapy. Prognosis is poor.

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
