---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 562
---

# Warthin Tumour

### Synonyms
*   Papillary cystadenoma lymphomatosum
*   Adenolymphoma

### Definition and Overview
Warthin tumour is the second most common benign salivary gland neoplasm (after [[pleomorphic adenoma]]). It is a slowly growing, painless, cystic lesion that almost exclusively arises within the parotid gland.

### Epidemiology & Clinical Features
*   **Incidence:** Accounts for approximately 8% to 10% of all parotid neoplasms.
*   **Age and Gender:** Typically affects patients in the 5th to 7th decades of life (40–70 years). Historically, it shows a strong male predominance.
*   **Site of Involvement:** Occurs almost exclusively in the parotid gland, most commonly presenting as a painless mass in the superficial lobe at the angle of the jaw. 
*   **Multiplicity:** It has a notable tendency to be multicentric and can be bilateral (10% of cases).

### Histogenesis (Origin)
The histogenesis of this tumour is unique. The most widely accepted theory is that the tumour develops from heterotopic salivary gland tissue that became trapped within a regional [[lymph node]] during embryogenesis. This explains the characteristic dense lymphoid stroma seen on microscopy. 

---

### Morphology

#### Gross Appearance
*   **Encapsulation:** The tumour is usually small, round-to-oval, lobulated, and encapsulated.
*   **Cut Surface:** Exhibits cystic spaces containing a thick, brownish, paste-like or mucin-containing secretion. 
*   **Architecture:** Narrow cysts or cleft (slit)-like spaces are visible, often displaying papillary projections that extend into the cystic lumen.

#### Microscopic Features
Warthin tumour is a biphasic tumour composed of two distinct components: an epithelial component and a reactive lymphoid stroma.

> [!warning] Diagram Alert
> microscopic features of Warthin tumour showing cystic spaces lined by a double-layered oncocytic epithelium projecting as papillae into the lumen, overlying a dense lymphoid stroma with prominent germinal centers

**1. Epithelial Component**
The epithelial lining forms papillary projections into cystic spaces. It is distinctly composed of a **double layer of epithelial cells**:
*   *Inner (luminal) cell layer:* Composed of tall columnar cells. These cells feature an abundant, finely granular, and intensely eosinophilic cytoplasm. Because of their granular mitochondrial-rich cytoplasm, they are termed oncocytic cells or oncocytes.
*   *Outer (basal) cell layer:* Composed of smaller cuboidal to polygonal cells resting on the basement membrane.
*   *Additional cells:* Occasional mucous secretory cells may be dispersed within the lining.

**2. Stromal Component**
*   The connective tissue stroma situated beneath the epithelium is characteristically replaced by a dense, reactive lymphoid stroma.
*   Frequent formation of well-developed lymphoid follicles with active germinal centers is a hallmark feature.

---

### Mnemonic for Quick Recall
To remember the salient features of Warthin tumour for exams, use the mnemonic **WARTHIN**:

*   **W** – **W**hite males (traditionally more common in males)
*   **A** – **A**denolymphoma (Synonym)
*   **R** – **R**egional lymph nodes (Originates from trapped heterotopic salivary gland tissue)
*   **T** – **T**wo-layered epithelium (Inner columnar oncocytes, outer cuboidal cells)
*   **H** – **H**istology shows cystic spaces and papillae
*   **I** – **I**nclusively found in the parotid gland
*   **N** – **N**odules of lymphoid tissue (germinal centers)

---

### Summary of the Biphasic Components

| Tumour Component | Cellular/Structural Characteristics | Key Function/Feature |
| :--- | :--- | :--- |
| **Epithelium (Luminal Layer)** | Tall columnar cells with granular, eosinophilic cytoplasm (oncocytes) | Lines the cystic spaces and forms papillary projections |
| **Epithelium (Basal Layer)** | Cuboidal to polygonal cells | Rests on the basement membrane |
| **Stroma** | Dense accumulation of lymphocytes forming lymphoid follicles | Contains active germinal centers; mimics a normal lymph node |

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
