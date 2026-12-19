---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 799
---

# Cervical Adenocarcinoma

### Epidemiology and Pathogenesis
Cervical adenocarcinoma is a malignant proliferation of the glandular epithelium that accounts for approximately 15% to 25% of all cases of cervical carcinoma. While [[squamous cell carcinoma]] remains the most common subtype (constituting about 80% of cases), both malignancies are strongly related to sexually transmitted infections with high-risk [[Human Papilloma Virus|human papillomavirus]] (HPV). 

Anatomically, the cervix is divided into the exocervix (lined by nonkeratinizing squamous epithelium) and the endocervix (lined by a single layer of columnar cells). Cervical adenocarcinoma specifically arises from the columnar cells lining the endocervix. The transition area between the squamous and columnar epithelium is known as the transformation zone, a critical site for neoplastic changes.

### Histological Subtypes
Histopathologically, cervical adenocarcinoma presents with specific morphological variants. The major types include:
1. **Well-differentiated mucus-secreting adenocarcinoma**: This is a common pattern characterized by prominent glandular structures and active production of mucin.
2. **Clear cell adenocarcinoma**: This variant is composed of distinct clear cells that contain abundant [[glycogen]] but strictly lack mucin.

> [!warning] Diagram Alert
> Microscopic illustration comparing well-differentiated mucus-secreting cervical adenocarcinoma alongside clear cell adenocarcinoma highlighting mucin versus glycogen presence

### Cytopathology and The Bethesda System
In the laboratory diagnosis of cervical lesions via Pap smear, the Bethesda System is utilized to classify cellular abnormalities. Under this system, precursor glandular cell abnormalities that exceed simple reparative changes are reported as Atypical glandular cells of undetermined significance (AGUS). 

When frank malignancy is detected, the cytopathologist must differentiate between primary endocervical adenocarcinoma and secondary involvement by endometrial adenocarcinoma.

**Table: Cytomorphological Differences Between Endocervical and Endometrial Adenocarcinoma**

| Feature | Endocervical Carcinoma | Endometrial Carcinoma |
| :--- | :--- | :--- |
| **Background** | Clean | Dirty, bloody |
| **Cell yield** | High (found mainly on cervical smears) | Low (found mainly on vaginal smears) |
| **Cell arrangement** | Clusters or sheets with ‘side-by-side’ grouping | Three-dimensional ‘cell ball’ or grape-like clusters |
| **Cytoplasm Amount** | Moderate (often in columnar configuration) | Small |
| **Cytoplasm Character**| Granular, well-stained, often producing mucin | Finely vacuolated, translucent, with ingested leucocytes |
| **Nuclei Size** | Large | Fairly small |

### Complications and Cause of Death
Advanced cervical carcinoma demonstrates a severe and aggressive pattern of local invasion. The tumor frequently invades directly through the anterior uterine wall and extends into the [[urinary bladder]]. This extensive pelvic infiltration physically blocks the [[ureters]]. The bilateral ureteral obstruction leads to profound hydronephrosis. Ultimately, this cascade results in postrenal failure, which is a highly common cause of death in patients suffering from advanced cervical carcinoma.

*Mnemonic for Advanced Cervical Cancer Complications:*
Remember the phrase **U**nfortunate **B**lockage **U**sually **H**alts **R**enals to recall the lethal sequence: 
**U**terus invasion $\rightarrow$ **B**ladder involvement $\rightarrow$ **U**reter obstruction $\rightarrow$ **H**ydronephrosis $\rightarrow$ **R**enal failure.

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
