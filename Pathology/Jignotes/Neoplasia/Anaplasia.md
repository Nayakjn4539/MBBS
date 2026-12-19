---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 207
---

# Anaplasia

**Definition and Concept**
*   Anaplasia literally translates to "form backward" or "backward formation".
*   It signifies a complete lack of differentiation or a reversal of cellular differentiation to a highly primitive level. 
*   Neoplasms that are composed entirely of undifferentiated cells are referred to as anaplastic tumors.
*   The presence of anaplasia is widely considered a definitive hallmark of [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|malignant transformation]] and is a strong morphological indicator of malignancy.

**Morphologic Features of Anaplastic Cells**
When examined microscopically, anaplastic cells display a constellation of characteristic structural alterations:

1.  **Pleomorphism**
    *   There is marked variation in both the size and shape of the tumor cells and their corresponding nuclei.
    *   Cells within the same tumor can range from abnormally small to exceptionally large.

2.  **Nuclear Abnormalities**
    *   **High Nucleocytoplasmic ratio (N:C ratio):** The relative size of the nucleus compared to the cytoplasm is massively increased. While normal cells typically have an N:C ratio of 1:4 or 1:6, anaplastic cells display ratios approaching 1:1.
    *   **Hyperchromasia:** Nuclei stain intensely dark (deeply basophilic) due to an abundance of DNA and coarsely clumped chromatin.
    *   **Prominent nucleoli:** The nucleoli are often grossly enlarged, prominent, and may be multiple in number.
    *   **Nuclear contour:** The nuclear membranes are frequently irregular, angulated, and indented.

3.  **Atypical Mitoses**
    *   Anaplastic tumors generally exhibit a high rate of [[mitosis]], reflecting rapid and uncontrolled cellular proliferation.
    *   The mitotic figures themselves are bizarre and highly atypical.
    *   Instead of normal bipolar spindles, one frequently observes tripolar spindles, quadripolar spindles, or chaotic multipolar arrangements.

4.  **Loss of Polarity**
    *   The normal, predictable orientation of cells to one another and to their underlying basement membrane is completely disrupted.
    *   Cells grow in a haphazard, disorganized fashion, failing to form recognizable glandular or architectural structures.

5.  **Tumor Giant Cells**
    *   Anaplastic malignancies often contain huge, bizarre cells possessing either a single massively polymorphic nucleus or multiple hyperchromatic nuclei. 

> [!warning] Diagram Alert
> A comparative microscopic illustration showing normal, well-differentiated epithelial cells arranged in an orderly fashion next to a chaotic cluster of anaplastic cells, highlighting pleomorphism, high N:C ratio, hyperchromatic nuclei, prominent nucleoli, tumor giant cells, and a tripolar mitotic figure.

**Clinical Significance**
*   Identifying anaplasia is critical because it almost exclusively points to a malignant neoplasm. 
*   While [[Tumors of Nasal Cavity#Benign Tumors|benign tumors]] mimic their tissue of origin and are well-differentiated, [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]] exist on a spectrum from well-differentiated to completely anaplastic.
*   As a general rule, the more anaplastic a tumor is, the more aggressive its biologic behavior, and the poorer the clinical prognosis for the patient.

**Comparison of Dysplasia and Anaplasia**
While both represent disordered growth, it is vital to distinguish between the two clinically and microscopically:

| Feature | Dysplasia | Anaplasia |
| :--- | :--- | :--- |
| **Hallmark of** | Pre-malignant change | Malignant transformation |
| **Tissue involved** | Mainly epithelium | Both epithelium and mesenchyme |
| **Cellular pleomorphism & nuclear atypia** | Present, but usually low grade | High grade and severe |
| **Mitotic figures** | Present, but usually not atypical | Abnormal and atypical figures present (e.g., tripolar, quadripolar) |
| **Tumor giant cells** | Absent | Frequently present |

**Mnemonic to remember the features of Anaplasia**
Think of the word **PLANT**:
*   **P** - **Pleomorphism** (variation in size and shape)
*   **L** - **Loss of polarity** (disorganized growth)
*   **A** - **Atypical mitoses** (bizarre spindles)
*   **N** - **Nuclear abnormalities** (hyperchromasia, high N:C ratio, prominent nucleoli)
*   **T** - **Tumor giant cells**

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
