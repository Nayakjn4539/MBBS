---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 826
---
# Metastatic Tumours of Ovary

Metastatic tumours account for a significant proportion of all ovarian malignancies. The ovary is a highly vascular organ and provides a favourable environment for the seeding and growth of malignant cells originating from extra-ovarian primary sites. 

### Routes of Metastasis
The spread of malignant cells to the ovarian stroma occurs via multiple pathways:
*   **Haematogenous spread**: Vascular dissemination from distant organs.
*   **Lymphatic spread**: Retrograde lymphatic flow from adjacent organs.
*   **Transcoelomic spread**: Direct seeding of the peritoneal cavity by tumours arising in adjacent intra-abdominal organs (e.g., stomach, colon, appendix).

### Common Primary Sites
To remember the most common primary malignancies that metastasize to the ovary, use this simple mnemonic:

> **MNEMONIC: BAGS**
> *   **B**reast (Invasive lobular carcinoma)
> *   **A**ppendix (Mucinous tumours)
> *   **G**astric (Diffuse gastric adenocarcinoma)
> *   **S**igmoid/Colon ([[Colorectal carcinoma]])

---

## Important Clinicopathological Entities

### 1. [[Krukenberg Tumour]]
The Krukenberg tumour is the most classic and frequently tested metastatic ovarian neoplasm. It represents a metastatic deposit from a primary diffuse gastric adenocarcinoma (also known as linitis plastica).

**Pathogenesis and Genetics**
*   Originates from a primary diffuse-type gastric carcinoma.
*   Associated with the mutation of the **CDH1 gene**, leading to a loss of **E-cadherin** (a cellular adhesion molecule). 
*   The loss of E-cadherin causes the tumour cells to become dyscohesive, facilitating deep invasion and subsequent [[metastasis]] to the ovaries.

**Morphology**
*   **Gross Appearance:** Characteristically presents as **bilateral** and symmetric enlargement of both ovaries. The masses are typically solid, nodular, and firm, often maintaining the general shape of the ovary without breaching the ovarian capsule.
*   **Microscopy:** The diagnostic hallmark is the presence of **signet-ring cells**. These are malignant cells characterized by abundant intracellular mucin that pushes the nucleus to the extreme periphery of the cell, giving it the appearance of a signet ring. These cells are found infiltrating a richly cellular proliferation of the ovarian stroma.

> [!warning] Diagram Alert
> Illustration showing a side-by-side comparison of a normal cell and a signet-ring cell, demonstrating the large cytoplasmic mucin vacuole displacing the nucleus to the periphery.

### 2. [[Pseudomyxoma Peritonei]]
This is a clinical condition characterized by the massive accumulation of gelatinous, mucinous ascites within the peritoneal cavity. 

**Aetiopathogenesis and Morphology**
*   Historically debated, it is now widely accepted that pseudomyxoma peritonei most commonly arises from a primary **mucinous tumour of the appendix** (which can be benign or malignant) that ruptures and seeds the peritoneal cavity and the ovary.
*   Results in a "jelly belly" clinical presentation due to copious extracellular mucin filling the abdomen and pelvis.
*   Ovarian involvement is frequently bilateral, mimicking a primary mucinous cystadenocarcinoma of the ovary, but true primary ovarian mucinous tumours rarely cause full-blown pseudomyxoma peritonei.

---

## Distinguishing Primary vs. Metastatic Ovarian Tumours

When an ovarian mass is discovered, differentiating a primary ovarian neoplasm from a metastatic tumour is critical for patient management. 

| Feature | Primary Ovarian Tumour | Metastatic Ovarian Tumour |
| :--- | :--- | :--- |
| **Laterality** | Usually Unilateral (except serous types which can be B/L) | Typically **Bilateral** (e.g., Krukenberg tumour) |
| **Size & Surface** | Can be massive; capsular breach or surface excrescences common | Usually smaller, solid; capsular surface often remains intact and smooth |
| **Microscopy** | Specific patterns (e.g., papillae, psammoma bodies in serous tumours) | Resembles the primary site (e.g., signet-ring cells for gastric origin) |
| **Clinical History** | No prior history of malignancy | History of [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] or [[breast carcinoma]] |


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
