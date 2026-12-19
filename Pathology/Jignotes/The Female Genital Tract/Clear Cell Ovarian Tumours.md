---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 817
---

# Clear Cell Ovarian Tumours

### Classification and Origin
**Clear cell ovarian tumours** represent a distinct subtype of **surface epithelial-stromal ovarian tumours**. 
*   **Histogenesis:** They are thought to arise via the neoplastic transformation of the **coelomic epithelium** (the surface epithelium of the ovary), which embryologically has the potential to differentiate into various epithelial linings of the female genital tract.
*   **Terminology:** Because of their characteristic histological architecture, they exhibit a **mesonephroid pattern** and have historically been referred to as **mesonephroid adenocarcinomas**. 

### Pathogenesis and Clinical Associations
*(Note: The specific genetic, prognostic, and clinical associations for clear cell ovarian tumours described below are drawn from standard medical pathology knowledge outside the provided sources, which you may want to independently verify.)*

*   **[[Endometriosis]] Association:** There is a well-documented and strong clinical association between clear cell carcinomas of the ovary and pre-existing **endometriosis**. They frequently arise within the wall of an **endometriotic cyst** (chocolate cyst).
*   **Genetic Profile:** These tumours commonly harbor somatic mutations in the *ARID1A* (a chromatin remodeling gene) and *PIK3CA* genes, reflecting a shared molecular lineage with **endometrioid tumours**.

### Morphological Features

#### Gross Pathology
*(Note: Specific gross details for this tumour subtype are supplemented from outside the provided sources.)*
*   Typically present as unilateral, large, solid, and cystic masses.
*   The cystic spaces may contain old haemorrhage (chocolate-coloured fluid) due to their frequent origin within **endometriosis**.
*   Solid areas are often grey-white to tan, fleshy, and frequently demonstrate foci of haemorrhage and necrosis.

#### Microscopic Pathology
*   **Cytoplasmic Clearing:** The tumour is defined by the presence of large malignant cells containing abundant, optically **clear cytoplasm**. This clearing is primarily due to the massive intracytoplasmic accumulation of **[[glycogen]]**, with a notable absence of mucin (a metabolic and staining feature shared with clear cell carcinomas of the lower genital tract).
*   **Architectural Patterns:** The tumour cells arrange themselves in various architectural patterns, most notably forming the classic **mesonephroid pattern**. 
    *   *(External Info)*: The growth patterns most frequently observed are solid, tubulocystic, and papillary.
*   **Hobnail cells**: *(External Info)* The tubules and cysts are frequently lined by distinctive hobnail cells. These are cells where the bulbous, hyperchromatic nucleus protrudes apically into the glandular or cystic lumen, resembling a hobnail.
*   **Stroma:** *(External Info)* The papillary structures often feature prominent, hyalinised (glassy) extracellular matrix cores.

> [!warning] Diagram Alert
> Microscopic appearance of clear cell ovarian carcinoma showing tubulocystic architecture lined by classic hobnail cells with apically protruding nuclei and abundant clear glycogen-rich cytoplasm, along with hyalinised papillary cores.

### Differential Diagnosis
To accurately diagnose a **clear cell carcinoma**, it must be differentiated from other **surface epithelial tumours**.

| Tumour Subtype | Origin/Differentiation | Key Microscopic Features |
| :--- | :--- | :--- |
| **Clear cell tumour** | Mesonephroid/Müllerian | Abundant **glycogen** (clear cytoplasm), **hobnail cells**, hyalinised stromal cores |
| **Serous cystadenocarcinoma** | Tubal (ciliated) | Complex branching papillae, cellular stratification, stromal invasion, and **psammoma bodies** |
| **Mucinous cystadenocarcinoma** | Endocervical/Intestinal | Tall columnar cells with apical **mucin vacuoles**, devoid of cilia |
| **Endometrioid tumour** | Endometrial | Tubular glands resembling normal or malignant endometrial tissue |
| **Brenner tumour** | Urothelial (Transitional) | Solid nests of transitional epithelium featuring characteristic **coffee bean nuclei** (longitudinal grooves) |

### Prognosis and Clinical Behavior
*(Note: Specific prognostic statistics are from outside the provided sources.)*
*   Unlike serous or mucinous tumours, **clear cell ovarian tumours** are almost exclusively malignant; benign and borderline variants are exceedingly rare.
*   They are known to be highly aggressive and generally carry a poorer prognosis compared to other surface epithelial tumours, largely due to their innate resistance to standard platinum-based chemotherapy regimens.
*   Paradoxically, they often present at an early stage (Stage I or II) because their association with endometriosis can cause symptomatic pelvic pain, leading to early imaging and surgical intervention.

### Mnemonic for Ovarian Surface Epithelial Tumours
To easily recall the primary types of **surface epithelial-stromal ovarian tumours**, use the mnemonic **"Sister Mary Enjoys Clear Brews"**:
*   **S**ister = **Serous tumour**
*   **M**ary = **Mucinous tumour**
*   **E**njoys = **Endometrioid tumour**
*   **C**lear = **Clear cell tumour**
*   **B**rews = **Brenner tumour**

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
