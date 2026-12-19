---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 815
---

# Mucinous Tumours of Ovary

**Overview**
Mucinous tumours represent a major morphological subtype of surface epithelial-stromal tumours of the ovary. They are characterized by cystic spaces lined by tall columnar epithelium that secretes mucin. They are generally less common than serous tumours and have a significantly lower incidence of bilaterality.

### Epidemiology and Genetics
* **Age Group:** They predominantly affect middle-aged women; they are rare before puberty and after menopause.
* **Genetics:** These tumours are frequently associated with KRAS mutations (in contrast to serous tumours which are linked to BRCA1, BRCA2, and p53 mutations).

### Classification and Pathology
Based on their biological behavior, mucinous tumours are classified into three distinct categories: benign, borderline, and malignant.

#### 1. Mucinous Cystadenoma (Benign)
* **Gross Morphology:** Usually presents as a very large, multiloculated cyst (can reach up to 50 cm in diameter). It is filled with thick, viscous, and sticky mucinous fluid. It is typically unilateral.
* **Microscopic Features:** The cystic loculi are lined by a single layer of tall columnar epithelium (resembling endocervical mucosa or intestinal epithelium). The cells display characteristic basal nuclei and abundant apical mucinous vacuoles. There is very little to no tendency for papillary proliferation.

> [!warning] Diagram Alert
> microscopic view of mucinous cystadenoma showing a single layer of tall columnar cells with apical mucin and basal nuclei lining cystic spaces

#### 2. Borderline Mucinous Tumour (Atypical Proliferating)
* **Microscopic Features:** Characterized by epithelial stratification (usually 2-3 cell layers thick) forming microscopic papillary tufts. Mild to moderate nuclear atypism and increased mitotic activity may be seen.
* **Crucial Diagnostic Point:** There is an absolute absence of stromal invasion, even on extensive tissue sampling (standard protocol requires taking one block for every 1–2 cm of tumour diameter). Deep epithelial invaginations may be present but should not be confused with true invasion.

#### 3. Mucinous Cystadenocarcinoma (Malignant)
Constitutes about 6–10% of all malignant primary ovarian tumours.
* **Gross Morphology:** Cystic and multiloculated, but commonly shows solid areas, [[haemorrhage]], and [[Tissue Necrosis|necrosis]]. Thickened firm areas are highly suspicious for malignancy.
* **Microscopic Features:** Shows piling up (stratification) of the malignant epithelium and definite evidence of stromal invasion. 
  * *Well-differentiated:* Gland-like structures lined by tall columnar mucin-producing cells with few mitoses.
  * *Moderately-differentiated:* Few well-defined glands lined by atypical epithelium with numerous mitoses.
  * *Poorly-differentiated:* Irregular nests and cords of highly atypical epithelium invading the stroma.

### Special Complication: [[Pseudomyxoma Peritonei]]
* Seen in 2–5% cases of ovarian mucinous tumours (and is also frequently associated with mucus-secreting appendiceal carcinomas).
* Characterized by massive gelatinous accumulation arranged in locules within the peritoneal cavity.
* Produces a gelatinous neoplastic mass which can cause extensive abdominal distension.

### Comparison: Serous Tumours vs. Mucinous Tumours

| Feature | Serous Tumours | Mucinous Tumours |
| :--- | :--- | :--- |
| **Frequency** | Most common ovarian tumour | Less common |
| **Malignancy Incidence** | Account for 60% of all malignant ovarian tumours | Account for only 10% of malignant ovarian tumours |
| **Age Affected (Malignant)**| 45–65 years | Middle age |
| **Bilateralism** | Common | Less common / Rare |
| **Gross Appearance** | Unilocular or few cysts filled with clear serous fluid | Multiloculated, large cysts filled with thick mucinous fluid |
| **Microscopy (Epithelium)** | Ciliated columnar epithelial cells | Tall columnar cells with apical mucin |
| **Psammoma bodies** | Present (in about 32% cases) | Absent |
| **Genetic Mutations** | BRCA1, BRCA2, p53 | KRAS |

### Mnemonic for Quick Recall
**M.U.C.I.N.**
* **M** - **M**ultiloculated cysts (can grow massively large)
* **U** - **U**nilateral (mostly)
* **C** - **C**olumnar cells (tall, with apical mucin and basal nuclei)
* **I** - **I**ntestinal or endocervical type epithelium
* **N** - **N**o Psammoma bodies (unlike serous tumours)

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
