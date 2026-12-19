---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 181
---
# Breast - Genetic Causes of Breast tumours

### Genetic Causes of Breast Tumours

While the majority of breast cancers are sporadic, approximately **2–5%** of cases are hereditary. A history of carcinoma in one breast increases the risk of developing carcinoma in the opposite breast by **3–4 times**. Genetic factors play a pivotal role in risk stratification, management, and prophylaxis.

#### 1. Major Susceptibility Genes: BRCA1 and BRCA2
Mutation of tumour suppressor genes BRCA1 and BRCA2 accounts for a significant portion of hereditary breast cancers.

**A. BRCA1 (Breast Cancer Susceptibility Gene 1)**
*   **Location:** Long arm of Chromosome 17 (17q).
*   **Risk:** Cumulative risk of breast cancer is 35–45%.
*   **Tumour Characteristics:**
    *   Usually **poorly differentiated**.
    *   Typically **invasive ductal carcinoma**.
    *   **Hormone Receptor Negative:** Often Estrogen Receptor (ER) negative, Progesterone Receptor (PR) negative, and HER2 negative (Triple Negative).
    *   More aggressive behaviour.
*   **Associations:** High association with Ovarian carcinoma.

**B. BRCA2 (Breast Cancer Susceptibility Gene 2)**
*   **Location:** Long arm of Chromosome 13 (13q).
*   **Tumour Characteristics:**
    *   Usually **well-differentiated**.
    *   Invasive carcinoma.
    *   **Hormone Receptor Positive:** Often ER positive.
*   **Associations:**
    *   Strongly associated with **Male breast carcinoma**.
    *   Associated with Prostate cancer.
    *   Associated with Pancreatic cancer.

> [!warning] Diagram Alert
> Chart showing the chromosomal locations of BRCA1 (Chr 17) and BRCA2 (Chr 13) and the associated organs at risk for cancer

#### Comparison of BRCA1 and BRCA2

| Feature | BRCA1 | BRCA2 |
| :--- | :--- | :--- |
| **Chromosomal Location** | Chromosome 17 | Chromosome 13 |
| **Pathology Grade** | High grade (Poorly differentiated) | Low/Intermediate grade (Well differentiated) |
| **Receptor Status** | Triple Negative (ER-, PR-, HER2-) | ER Positive (Hormone sensitive) |
| **Male Breast Cancer** | Low risk | **High risk** |
| **Ovarian Cancer Risk** | Very High (20-40%) | High (10-20%) |
| **Other Cancers** | Colon | Prostate, Pancreas, Gallbladder, Stomach, Melanoma |

#### 2. Other Genetic Syndromes Associated with Breast Cancer

Several other hereditary syndromes carry an increased risk of breast malignancy:

*   **[[TP53 gene#Li-Fraumeni Syndrome|Li-Fraumeni Syndrome]]**:
    *   Caused by a mutation in the **p53** tumour suppressor gene.
    *   Associated with soft tissue sarcomas, osteosarcomas, brain tumours, and adrenocortical carcinoma.
*   **Cowden's Syndrome**:
    *   Caused by a mutation in the **PTEN** gene.
    *   Characterized by multiple hamartomas.
    *   Increased risk of breast, thyroid, and uterine cancer.
*   **[[Peutz-Jeghers Syndrome]]**:
    *   Caused by **STK11/LKB1** gene mutation.
    *   Characterized by intestinal polyps and mucocutaneous pigmentation (perioral melanosis).
    *   Increases risk of breast cancer significantly.
*   **Ataxia-Telangiectasia**:
    *   Caused by mutation in the **ATM** gene.
    *   Carriers have an increased risk of breast cancer.

#### 3. Somatic Genetic Mutations
These occur in the tumour tissue itself but are generally not inherited.

*   **HER2/neu (Human Epidermal Growth Factor Receptor 2):**
    *   A transmembrane growth factor receptor.
    *   Mutation/Amplification is seen in **30%** of invasive ductal carcinomas.
    *   Associated with poor prognosis.
    *   Target for therapy: **[[Trastuzumab]]** (Herceptin) targets HER2-positive tumours.

#### 4. Risk Assessment Tools
Tools are used to calculate the probability of developing breast cancer based on genetic and personal history.

*   **Modified Gail Model**:
    *   Used to assess risk.
    *   **Parameters include:**
        1.  Current Age.
        2.  Age at menarche.
        3.  Age at first live birth (nulliparity increases risk).
        4.  Race/Ethnicity.
        5.  Number of first-degree relatives with breast cancer.
        6.  Number of previous breast biopsies.
        7.  Presence of proliferative lesion with atypia.

*   **Relative Risk (RR)**:
    *   RR 2.0: Risk is twice that of the normal population.
    *   RR 0.5: Risk is 50% less than the normal population.

#### 5. Management of High-Risk Genetic Carriers

*   **Surveillance:**
    *   Earlier and more frequent screening.
    *   **MRI Breast**: Highly sensitive; recommended for screening women with familial breast cancer or BRCA mutations as mammograms may have false negatives in dense breasts.
*   **Prophylaxis:**
    *   **Chemoprevention:** Selective Estrogen Receptor Modulators (SERMs) like Tamoxifen or Raloxifene.
    *   **Surgical:** Bilateral prophylactic Mastectomy and/or prophylactic oophorectomy in BRCA carriers.

---
### Mnemonics
*   **BRCA1 vs BRCA2 Locations:**
    *   **BRCA1** has **4** letters -> Chromosome **1** + **4** + **2** (just remember **17**). Or simply: **BRCA1** is on **17** (The number 1 looks like the 1 in 17).
    *   **BRCA2** is on **13** (Unlucky for some, causes Male Breast Cancer).
*   **Li-Fraumeni:** **Li**ve **Fr**eely with **p53** (protects 53 types of tissues - exaggeration, but reminds of the wide spectrum).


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
