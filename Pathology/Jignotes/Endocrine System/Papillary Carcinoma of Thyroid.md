---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 871
---

# Papillary Carcinoma of Thyroid

### Epidemiology and Incidence

- **Frequency:** It is the most common [[malignant tumour]] of the [[thyroid gland]], accounting for **75-85%** of all `thyroid cancers.
- **Age:** Can occur at any age, but peak incidence is seen in young adults between **20 to 40 years**.
- **Sex:** Shows a marked female preponderance.

### Etiopathogenesis and Risk Factors

The development of papillary thyroid carcinoma involves a combination of environmental and genetic factors:

- **Radiation Exposure:** The single most important environmental risk factor. There is a high incidence in individuals exposed to [[Radiation Carcinogenesis#Ionizing Radiation|ionizing radiation]] during childhood or young adulthood (e.g., head and neck irradiation, atomic bomb survivors).
- **Dietary Factors:** Increased incidence is noted in regions with `iodine excess (often following the addition of iodine to the diet in endemic goitre regions).
- **Genetic Alterations:**
  - **BRAF mutation (V600E):** The most common genetic alteration.
  - **RET/PTC rearrangement:** Seen in approximately 20% of cases. `RET gene is located on chromosome 10q.
  - **NTRK1 gene rearrangement:** Located on chromosome 1q, seen in 5-10% of cases.

### Clinical Features

- Typically presents as an asymptomatic, painless, [[solitary thyroid nodule]].
- Appears as a **"cold nodule"** on `radioactive iodine uptake studies.
- **Lymphatic Spread:** Metastasis to cervical lymph nodes is very common and is often the first clinical manifestation of the disease.
- **Haematogenous Spread:** Spread via blood vessels to distant organs (like lungs or bones) is rare.

### Gross Morphology

- The tumour ranges from microscopic foci to large nodules up to 10 cm in diameter.
- It is generally unencapsulated, poorly delineated, and highly infiltrative.
- The cut surface is greyish-white, hard, and scar-like.
- Occasionally, the tumour may undergo cystic degeneration, forming a papillary cystadenocarcinoma with numerous papillae projecting into the cystic space.
- Foci of `calcification may be palpable or visible.

> [!warning] Diagram Alert
> gross appearance of papillary carcinoma of thyroid showing a grey-white solid tumour mass with irregular infiltrative borders

### Microscopic Features (Diagnostic Hallmarks)

The diagnosis of [[papillary carcinoma]] is strictly based on its characteristic **nuclear features**, which can be easily appreciated on fine needle aspiration cytology (FNAC) or tissue biopsy.

- **Papillary architecture:** True branching papillae are present, consisting of a central `fibrovascular stalk covered by a single or stratified layer of cuboidal to columnar tumour cells.
- **Nuclear Alterations (Crucial for diagnosis):**
  - **Orphan Annie eye nuclei:** The nuclei have finely dispersed, powdery `chromatin, imparting an optically clear or ground-glass appearance.
  - **Nuclear grooves:** Longitudinal infoldings of the nuclear membrane, giving a `coffee bean nuclei appearance.
  - **Intranuclear pseudoinclusions:** Invaginations of the eosinophilic [[cytoplasm]] into the nucleus.
- **Psammoma bodies:** Present in about 50% of cases. These are small, concentric, laminated, calcified spherules representing `dystrophic calcification in the stroma (often at the tips of the papillae).

> [!warning] Diagram Alert
> microscopic view of papillary carcinoma of thyroid illustrating branching papillae with fibrovascular cores, optically clear orphan annie eye nuclei, and concentric psammoma bodies

### Histological Variants

1.  **Follicular variant:** The tumour has a predominantly follicular architecture (no papillae) but retains the characteristic `nuclear features of papillary carcinoma. Behaves similarly to classic papillary carcinoma.
2.  **Tall cell variant:** Characterized by tall columnar cells. Tends to be more aggressive with a higher rate of vascular invasion and extrathyroidal extension.
3.  **Diffuse sclerosing variant:** Occurs in younger individuals, often presenting with bilateral thyroid involvement and extensive fibrosis.

### Prognosis

- The prognosis is **excellent**, with a 10-year survival rate of **80-95%**.
- Unlike many other `carcinomas, the presence of regional lymph node metastasis does not significantly worsen the prognosis.

### Quick Review Table

| Feature                    | Description                                                     |
| :------------------------- | :-------------------------------------------------------------- |
| **Origin**                 | Follicular epithelial cells                                 |
| **Most common mutation**   | BRAF V600E, `RET/PTC rearrangement`                         |
| **Key risk factor**        | Childhood `radiation exposure                                   |
| **Spread**                 | `Lymphatic spread (cervical nodes)                              |
| **Diagnostic nuclei**      | `Orphan Annie eye nuclei`, `Nuclear grooves`, `Pseudoinclusions |
| **Characteristic finding** | `Psammoma bodies`                                               |
| **Prognosis**              | Excellent                                                       |

### Mnemonic for Microscopic Features

To remember the diagnostic histological features of Papillary Carcinoma, use the mnemonic **POP IN**:

- **P** - `Psammoma bodies`
- **O** - `Orphan Annie eye nuclei` (optically clear)
- **P** - Papillary pattern with `fibrovascular stalk`
- **I** - `Intranuclear pseudoinclusions`
- **N** - `Nuclear grooves` (coffee bean appearance)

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
