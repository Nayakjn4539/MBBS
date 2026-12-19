---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 795
---

# Acute Cervicitis

### Cervicitis

*(Note: The provided sources specifically detail the etiology, predisposing factors, and morphologic features of **[[chronic cervicitis]]** rather than acute cervicitis)*. 

#### Etiology and Causative Organisms
Inflammation of the cervix is frequently caused by alterations in the normal flora or the introduction of sexually transmitted pathogens.

| Microbial Category | Specific Organisms |
| :--- | :--- |
| **Normal Mixed Vaginal Flora** | Streptococci, enterococci (e.g., *[[Escherichia coli]]*), and staphylococci |
| **Other Infecting Organisms** | Gonococci, *[[Trichomonas vaginalis]]*, *[[Candida albicans]]*, and [[HSV Infection\|herpes simplex]] |

#### Predisposing Factors
Several mechanical, physiological, and hormonal factors make the [[cervical mucosa]] susceptible to inflammation.

**Mnemonic to remember predisposing factors: S.I.T.E.**
*   **S** - **Sexual intercourse**
*   **I** - **Instrumentation** (medical or surgical procedures)
*   **T** - **Trauma** of childbirth
*   **E** - **Oestrogen** imbalance (excess or deficiency)

#### Morphological Features of Chronic Cervicitis

> [!warning] Diagram Alert
> Illustration showing the gross appearance of an everted ectocervix with Nabothian cysts, alongside a microscopic view depicting subepithelial mononuclear inflammatory infiltrates and squamous metaplasia.

**1. Gross Pathology**
*   **Appearance:** Eversion of the ectocervix accompanied by hyperaemia, oedema, and a granular surface.
*   **Characteristic Lesions:** Presence of **Nabothian cysts** (retention cysts), which are grossly visible from the surface as pearly grey vesicles.

**2. Microscopic Features**
*   **Inflammatory Infiltrate:** Extensive subepithelial infiltration composed primarily of chronic inflammatory cells: [[lymphocytes]], plasma cells, large mononuclear cells, and a few scattered [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **Follicular Cervicitis:** A specific pattern characterized by the formation of prominent lymphoid follicles within the cervical tissue.
*   **Epithelial Changes:** The surface epithelium may remain normal or undergo **squamous metaplasia**. 
*   **Epidermidisation:** In cases of [[uterine prolapse]], the squamous epithelium of the ectocervix may develop surface keratinisation and hyperkeratosis.

**3. Diagnostic Pitfall**
*   *Crucial Note for Pathologists:* Areas of intense squamous metaplasia and hyperkeratosis can closely mimic the appearance of a well-differentiated **squamous carcinoma** upon a cursory microscopic evaluation. Careful examination is required to differentiate between benign reactive changes and true malignancy.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
