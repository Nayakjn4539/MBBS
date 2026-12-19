---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 847
---

# Breast Carcinoma in Males

**Epidemiology and Incidence**

- Represents a rare malignancy, with an incidence of approximately **1%** of that seen in female [[breast carcinoma]].
- Typically affects older men and presents later in life.

**Etiology and Risk Factors**
The risk factors for male breast cancer largely mirror those in females, primarily driven by states of relative hyperestrinism or inherited genetic susceptibilities.

- **Hormonal Imbalance:** Conditions leading to excess systemic estrogen, such as [[Primary Biliary Cirrhosis|liver cirrhosis]] (due to decreased catabolism of steroid hormones).
- **Chromosomal Disorders:**
  - **[[Klinefelter syndrome]] (47,XXY):** Associated with 3–8% of male breast cancer cases.
- **Genetic Mutations:**
  - **BRCA2 mutation:** Located on chromosome 13q; mutations here are strongly associated with male breast cancer (unlike BRCA1 which is primarily linked to females). _(Mnemonic: BRCA **2** is for **2** genders)._
  - **PTEN gene mutation:** Associated with Cowden syndrome, which increases the risk for both male and female breast cancers.

> [!warning] Diagram Alert
> flowchart showing the converging genetic (BRCA2, PTEN) and hormonal (Klinefelter, Liver Cirrhosis) risk factors leading to male breast carcinoma

**Clinical Presentation**

- Most commonly presents as a painless, firm, palpable subareolar swelling or mass.
- Because the male breast lacks the significant volume of adipose tissue and parenchymal cushioning seen in females, the tumor rapidly involves and infiltrates adjacent structures.
- Early invasion of the overlying skin (causing [[Nipple Disorders#Nipple Retraction|nipple retraction]] or ulceration) and the underlying chest wall is a characteristic clinical feature of this disease.

**Morphology and Histopathology**
The normal male breast comprises an arborizing system of ducts surrounded by connective tissue, but it lacks true lobules (lobule formation is rare even in hyperplastic states like gynaecomastia).

- **Most Common Type:** Because of the lack of lobules, infiltrating ductal carcinoma (IDC) is the predominant histologic variant.
- **Rare Types:** Lobular carcinoma is exceptionally rare due to the native absence of terminal lobules in the male breast.
- Histological features like desmoplasia, nuclear pleomorphism, and atypical mitoses are identical to those seen in female breast cancers.

**Diagnosis and Markers**

- **Cytology/Biopsy:** Diagnosed via fine needle aspiration cytology (FNAC) or core needle biopsy.
- **Tumor Markers:** Serum CA 15-3 can be elevated and is used as a systemic marker for breast carcinoma.
- **Receptor Status:** The vast majority of male breast cancers are strongly positive for estrogen receptor (ER) and progesterone receptor (PR), making them highly responsive to hormonal therapies like Tamoxifen.

**Comparison: Gynaecomastia vs. Male Breast Carcinoma**

| Feature                | Gynaecomastia                                                                                             | Male Breast Carcinoma                                                                        |
| :--------------------- | :-------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------- |
| **Nature of Lesion**   | Benign, hyperplastic                                                                                      | Malignant, neoplastic                                                                            |
| **Laterality**         | Frequently bilateral                                                                                      | Usually unilateral                                                                               |
| **Clinical Palpation** | Soft to firm, mobile subareolar mass                                                                      | Hard, fixed, irregular mass                                                                      |
| **Skin/Chest Wall**    | No invasion, no retraction                                                                                | Early invasion, skin/nipple retraction common                                                    |
| **Microscopy**         | Hyperplasia of ductal epithelium and myoepithelial cells with dense collagenous connective tissue | Infiltrating malignant epithelial cells lacking myoepithelial layers; destructive growth pattern |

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
