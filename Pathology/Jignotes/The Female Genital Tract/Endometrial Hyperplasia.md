---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 803
---

# Endometrial Hyperplasia

### Definition
Endometrial hyperplasia is defined as the abnormal proliferation of endometrial glands and endometrial stroma leading to a thickened endometrium. It is clinically significant due to the presence of cytologic atypia in some forms, which is a direct precursor to endometrial carcinoma.

### Clinical Presentation
The condition is most commonly associated with **abnormal uterine bleeding**, manifesting as prolonged, profuse, and irregular bleeding in menopausal or postmenopausal women. 

### Aetiopathogenesis
The fundamental pathogenic mechanism is **prolonged oestrogenic stimulation** that is unopposed by any progestational activity. This unopposed oestrogen drives the continuous proliferation of the endometrial lining.

**Associated Conditions:**
*   Stein-Leventhal syndrome (Polycystic ovarian disease)
*   Functioning granulosa-theca cell tumours of the ovary
*   Adrenocortical hyperfunction
*   Prolonged administration of exogenous oestrogen therapy

> **Mnemonic to remember the causes of Endometrial Hyperplasia:**
> **SAGE**
> **S** – Stein-Leventhal syndrome
> **A** – Adrenocortical hyperfunction
> **G** – Granulosa-theca cell tumours
> **E** – **E**xogenous Oestrogens

### Classification
There are two widely utilized classification systems for endometrial hyperplasia.

**1. International Society for Gynaecological Pathology (ISGYP) Classification**:
*   Simple hyperplasia without atypia (also known as Cystic glandular hyperplasia)
*   Simple hyperplasia with atypia
*   Complex hyperplasia without atypia (Complex non-atypical hyperplasia)
*   Complex hyperplasia with atypia (Complex atypical hyperplasia)

**2. World Health Organization (WHO) Classification**:
Recently, the WHO recommended simplifying the categories into two major groups based on the presence or absence of cytologic atypia:
*   **Non-atypical hyperplasia**
*   **Atypical hyperplasia** / Endometrial intraepithelial neoplasia (EIN)

### Morphologic Features
> [!warning] Diagram Alert
> Microscopic comparison of simple vs complex endometrial hyperplasia highlighting glandular crowding, architectural complexity, and cellular atypia

**Gross Morphology:**
*   Presents as diffuse thickening of the endometrium with a velvety appearance.
*   May also manifest as a focal overgrowth that can be easily mistaken for an endometrial polyp.

**Microscopic Morphology:**
The defining hallmark is an increase in the number of endometrial glands relative to the stroma.

| Subtype | Microscopic Features | Malignant Potential |
| :--- | :--- | :--- |
| **Simple hyperplasia without atypia** (Cystic glandular hyperplasia) | Varying-sized glands, many of which are cystically dilated and lined by atrophic epithelium. Scanty mitoses and **no cytologic atypia**. The stroma between glands is sparsely cellular and oedematous. | Very low |
| **Complex hyperplasia without atypia** | Increase in number and size of glands closely packed in a back-to-back arrangement. Glands show marked irregular outlines with branching and out-pouching. Stroma is dense, cellular, and compact. **No cytologic atypia**. | Low (approx. 3%) |
| **Complex hyperplasia with atypia** (Endometrial intraepithelial neoplasia) | Complex architectural glandular patterns with distinct **cellular atypia**. Often difficult to differentiate from a well-differentiated endometrial carcinoma on biopsy. | High (20–30% of these cases show foci of endometrial carcinoma on subsequent hysterectomy) |

### Molecular Genetics & Malignant Progression
Endometrial hyperplasia (specifically atypical hyperplasia/EIN) is a direct precursor to **Type I endometrial carcinoma** (Endometrioid carcinoma). 

The evolution from a hyperplastic state to outright malignancy is driven by several key molecular and genetic abnormalities:
*   **PTEN abnormality** (an early and prominent mutation)
*   Mutations in **ARID1A** (a chromatin regulator), **PIK3CA**, **CTNNB1** (Wnt signalling), and **FGFR2**
*   **Microsatellite instability** and **KRAS** abnormalities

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
