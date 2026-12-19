---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 221
---

# PTEN gene and cancer

# PTEN Gene in Neoplasia

### Basic Characteristics
The PTEN gene (Phosphatase and Tensin homolog) is a critical tumor suppressor gene located on chromosome 10. Its primary biochemical role is to function as a lipid phosphatase within the cell.

### Molecular Mechanism and Pathogenesis
*   **Normal Function:** Normally, the PTEN protein acts as a critical "brake" or negative regulator of the PI3K/AKT signaling cascade. This pathway is responsible for promoting cell survival, [[cellular metabolism]], and cell proliferation.
*   **Malignant Transformation:** Loss of PTEN gene function commonly occurs in many human cancers through mechanisms such as gene deletion, deleterious point mutations, or epigenetic silencing. 
*   **Result:** When PTEN is inactivated or lost, the PI3K/AKT pathway remains constitutively active, leading to unregulated cell growth and resistance to [[apoptosis]] (evasion of cell death).

> [!warning] Diagram Alert
> Flowchart showing the PI3K/AKT signaling pathway with PTEN acting as an inhibitor, demonstrating how the loss of PTEN leads to unchecked cell proliferation and tumor progression

### Associated Familial Syndrome: Cowden Syndrome
Germline mutations (inherited mutations) in the PTEN gene give rise to Cowden syndrome, which is an autosomal dominant disorder. 
*   **Benign Lesions:** Patients frequently develop multiple benign growths, most notably skin appendage tumors (such as trichilemmomas) and [[Hamartomatous Polyps - Juvenile#Hamartomatous Polyps|hamartomatous polyps]] in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Malignant Potential:** These individuals carry a highly increased incidence of developing specific epithelial cancers.

### Cancers Associated with PTEN Mutations
Both sporadic (acquired) and familial (inherited) mutations in the PTEN gene are strongly linked to the following [[Xeroderma Pigmentosum#Malignancies|malignancies]]:
*   **Endometrial Carcinoma:** Frequent somatic mutations in PTEN are a hallmark of Type I [[endometrial cancer]] (endometrioid type).
*   **[[Breast Carcinoma]]:** Increased risk is seen in both males and females with PTEN defects.
*   **Prostate Carcinoma:** Often associated with PTEN loss.
*   **Thyroid Carcinoma:** Increased risk of thyroid neoplasms.

### Summary of PTEN Gene Associations

| Gene / Chromosome | Gene Type | Associated Syndrome | Associated Malignancies |
| :--- | :--- | :--- | :--- |
| **PTEN** (Chr 10) | Tumor suppressor gene | Cowden syndrome | Endometrial carcinoma, Prostate carcinoma, Breast carcinoma, Thyroid carcinoma |

> **Mnemonic for Cowden Syndrome features (PTEN)**
> **P** - Polyps (Hamartomatous) / Prostate cancer
> **T** - Trichilemmomas / Thyroid cancer
> **E** - Endometrial cancer
> **N** - Neoplasms of the breast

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
