---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 814
---

# Serous Tumours of Ovary

Serous tumours are the most common type of ovarian tumours, constituting the largest subgroup of surface epithelial tumours (which account for 60-70% of all ovarian neoplasms). They are derived from the coelomic epithelium (surface epithelium of the ovary), which embryologically differentiates to resemble the epithelial lining of the fallopian tube (ciliated serous cells).

Based on their biologic behaviour, cellular atypia, and presence of stromal invasion, serous tumours are classified into three distinct categories:
1. **Clearly Benign:** Serous cystadenoma
2. **Borderline (Atypical Proliferating):** Borderline serous tumour
3. **Clearly Malignant:** Serous cystadenocarcinoma

> [!warning] Diagram Alert
> flowchart showing the classification of surface epithelial ovarian tumours focusing on the serous lineage

---

### 1. Benign Serous Tumours (Serous Cystadenoma)

Serous cystadenomas are common, benign [[cystic neoplasms]] typically seen in adults (from the second decade onwards).

*   **Gross Morphology:**
    *   Usually large, averaging 5-15 cm in diameter.
    *   Present as a unilocular cyst or multilocular mass.
    *   The outer surface is smooth and glistening.
    *   The cystic cavity is filled with clear, watery serous fluid.
    *   Inner lining is mostly smooth, but may show small, broad papillary excrescences.
*   **Microscopic Features:**
    *   Lined by a single layer of well-oriented, tall columnar ciliated [[Simple diffusion|epithelial cells]] (resembling normal tubal mucosa).
    *   If papillary projections are present, they have a prominent fibrovascular stalk covered by a single layer of benign epithelium.
    *   *No* evidence of nuclear atypia, mitosis, or stromal invasion.

---

### 2. Borderline Serous Tumours (Atypical Proliferating)

These tumours represent a transition state with intermediate malignant potential. They exhibit cellular atypia and complex architecture but lack destructive tissue invasion.

*   **Gross Morphology:**
    *   Similar to benign cysts but often display more numerous and complex papillary excrescences on the inner cystic wall or occasionally on the external surface.
*   **Microscopic Features:**
    *   Epithelial stratification (usually 2-3 cell layers thick).
    *   Formation of complex microscopic papillary tufts.
    *   Detachment of cell clusters from their site of origin into the cystic lumen.
    *   Moderate nuclear atypism and increased mitotic activity.
    *   **Crucial Diagnostic Feature:** *Complete absence of stromal invasion*, even on extensive sampling. Deep epithelial invaginations may be seen but should not be confused with true invasion.

---

### 3. Malignant Serous Tumours (Serous Cystadenocarcinoma)

Serous cystadenocarcinoma is the most common malignant tumour of the ovary, typically arising in women between 45 and 65 years of age.

*   **Genetics & Risk Factors:**
    *   Strong association with nulliparity and a positive family history.
    *   Genetic mutations frequently involve BRCA1, BRCA2, and p53 (especially in high-grade tumours).
*   **Gross Morphology:**
    *   Predominantly solid with variable cystic areas.
    *   The external surface is often irregular with nodular or papillary growths.
    *   The cavity is filled with soft, friable, and bulky tumour papillae.
    *   Areas of [[haemorrhage]] and tumour necrosis are common.
    *   Capsular invasion and solid fixation to surrounding pelvic structures are frequently observed.
*   **Microscopic Features:**
    *   **Well-differentiated:** Well-formed papillary structures with prominent fibrous stalks. 
    *   **Moderately-differentiated:** Papillae are crowded together, obscuring individual stalks.
    *   **Poorly-differentiated:** Papillary pattern is obliterated; the tumour grows as solid sheets of pleomorphic anaplastic cells.
    *   Marked cellular atypia, high nuclear-cytoplasmic ratio, and prominent mitotic figures.
    *   **Definitive stromal invasion** by clusters of anaplastic tumour cells.
    *   **Psammoma bodies:** Small, concentric, calcified, basophilic spherules are present in about 32% of cases (their presence is often associated with a slightly better survival rate).

> [!warning] Diagram Alert
> microscopic view of serous cystadenocarcinoma showing complex papillae infiltrating the stroma and presence of concentric psammoma bodies

---

### Comparative Summary of Serous Tumours

| Feature | Serous Cystadenoma (Benign) | Borderline Serous Tumour | Serous Cystadenocarcinoma (Malignant) |
| :--- | :--- | :--- | :--- |
| **Gross Appearance** | Smooth, thin-walled cyst, clear fluid | Complex papillae | Solid & cystic, bulky friable masses, haemorrhage |
| **Epithelial Lining** | Single cell layer | Stratified (2-3 layers) | Multilayered, disorganized |
| **Cellular Atypia** | Absent | Mild to Moderate | Marked (Anaplasia) |
| **Mitotic Activity** | Rare/Absent | Increased | Highly prominent and atypical |
| **Stromal Invasion** | **Absent** | **Absent** | **Present** (Diagnostic hallmark) |
| **Psammoma bodies**| Rare | Occasionally present | Frequently present (32%) |

---

### Tumour Spread and Clinical Markers

*   **Spread:** Malignant serous tumours spread rapidly via direct seeding into the peritoneal cavity (transcoelomic spread), leading to massive [[ascites]] and omental caking. Lymphatic spread to regional pelvic lymph nodes and para-aortic lymph nodes is also common.
*   **Tumour Marker:** CA-125 is markedly elevated in the serum of most patients with serous carcinoma and is highly useful for monitoring treatment response and detecting recurrence. 

---

### Mnemonic for Malignant Serous Tumours

Remember the features of **Serous Cystadenocarcinoma** using the mnemonic **SPAM CA**:
*   **S** - **S**erous fluid & **S**olid/cystic mass 
*   **P** - **P**sammoma bodies & **P**apillary projections
*   **A** - **A**naplasia & **A**scites (due to peritoneal seeding)
*   **M** - **M**ultilayered epithelium & **M**utations (BRCA1/BRCA2)
*   **C** - **C**A-125 elevation
*   **A** - **A**ggressive (Invades stroma)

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
