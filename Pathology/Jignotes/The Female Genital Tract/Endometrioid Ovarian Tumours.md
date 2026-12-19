---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 816
---

# Endometrioid Ovarian Tumours

### Introduction and Overview
Endometrioid ovarian tumours are a prominent subtype of surface epithelial-stromal ovarian tumours. They comprise approximately 20% of all ovarian tumours. Unlike serous and mucinous tumours which have well-defined benign, borderline, and malignant categories, almost all endometrioid tumours are frankly malignant and are designated as endometrioid adenocarcinoma. There are no clearly defined criteria for borderline endometrioid tumours. 

### Epidemiology and Associations
* **Age of Onset:** They most frequently occur in women in the 5th to 6th decades of life (perimenopausal and postmenopausal age groups).
* **Laterality:** These tumours are bilateral in approximately 30% of cases.
* **Key Clinical Associations:**
  * **[[Endometriosis]]:** Approximately 15-20% of cases are associated with coexisting pelvic endometriosis. Because of this strong association, some experts suggest that these tumours arise through the malignant transformation of endometriosis.
  * **Endometrial Carcinoma:** In 15-30% of cases, patients have a concurrent, separate primary endometrial carcinoma in the uterus. 

### Pathogenesis and Genetics
The pathogenesis of endometrioid ovarian tumours frequently shares genetic alterations seen in Type I endometrial carcinoma. These include mutations in genes such as *PTEN*, *ARID1A* (a chromatin regulator), *KRAS*, *beta-catenin* (*CTNNB1*), and *PIK3CA*, along with microsatellite instability.

> [!warning] Diagram Alert
> A flowchart demonstrating the pathogenesis of endometrioid ovarian tumours, starting from coelomic epithelium or endometriosis deposits, leading to atypical hyperplasia, and finally mutating via PTEN/ARID1A pathways into endometrioid adenocarcinoma.

### Morphological Features

#### Gross Pathology
* The tumours present as masses that are partly solid and partly cystic.
* Foci of haemorrhages are frequently observed, especially if there is a rare benign variant.

#### Microscopic Pathology (Histopathology)
* **Glandular Pattern:** The defining microscopic feature is a typical glandular pattern that closely resembles uterine endometrioid adenocarcinoma. This distinguishes it from serous and mucinous carcinomas. 
* **Squamous Metaplasia:** Foci of benign squamous metaplasia are frequently found within the glandular epithelium. When this metaplasia is prominent, the tumour is historically referred to as an adenoacanthoma.
* **Mixed Patterns:** It is not uncommon to find a papillary pattern or mixed foci of serous carcinoma and mucinous carcinoma alongside the endometrioid components. 
* **Benign Variants:** True benign variants are exceptionally rare but, when present, closely resemble endometriosis with cystic changes.

### Comparative Features of Surface Epithelial Tumours

| Feature | Serous Tumours | Mucinous Tumours | Endometrioid Tumours |
| :--- | :--- | :--- | :--- |
| **Origin** | Coelomic epithelium (tubal differentiation) | Coelomic epithelium (endocervical/intestinal differentiation) | Coelomic epithelium or Endometriosis (endometrial differentiation) |
| **Malignancy Potential** | Frequently benign, borderline, or malignant | Mostly benign (80%), some malignant | Almost always malignant |
| **Laterality** | Frequently bilateral (especially malignant) | Usually unilateral | Bilateral in 30% of cases |
| **Hallmark Microscopic finding** | Ciliated columnar epithelial cells, Psammoma bodies | Tall columnar cells with apical mucin | Glands resembling endometrium, squamous metaplasia |

### Easy-to-Remember Mnemonic

> **The "3 E's" of Endometrioid Tumours**
> * **E**ndometriosis-associated (arises from or coexists with it)
> * **E**ndometrial Carcinoma coexistence (check the uterus!)
> * **E**pithelial origin (surface epithelial-stromal tumour)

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
