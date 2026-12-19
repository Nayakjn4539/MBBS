---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 385
---

### Growth Hormone Excess

Growth hormone (GH) excess during childhood or adulthood leads to abnormal somatic growth and distinct clinical syndromes depending on the status of the skeletal epiphyses. 

*   **[[Gigantism]]**: Occurs when excess [[growth hormone]] secretion happens *before* the fusion of the skeletal epiphyses, leading to generalized somatic overgrowth and rapid growth acceleration.
*   **[[Acromegaly]]**: Occurs when increased growth hormone secretion happens *after* the fusion of the skeletal epiphyses, leading to structural tissue enlargement without an increase in linear height.

#### Etiology
*   **GH-secreting pituitary adenoma**: The most common cause of growth hormone excess.
*   **McCune-Albright syndrome**: Occasionally associated with growth hormone excess. This syndrome classically presents with polyostotic fibrous dysplasia, café-au-lait pigmentation, and autonomous endocrine hyperfunction.

---

### Clinical Features

The clinical presentation varies depending on the patient's age and the size of the pituitary tumor.

**1. Growth and Skeletal Manifestations**
*   **In Children (Gigantism)**: Rapid growth acceleration, abnormally [[tall stature]], and an enlarged physical build.
*   **In Adolescents/Adults (Acromegaly)**: 
    *   Coarse facial features
    *   Prognathism (prominent jaw)
    *   Broad nose and large tongue (macroglossia)
    *   Bushy eyebrows
    *   Thick skin
    *   Enlarging hands and feet
    *   Dorsal kyphosis

**2. Tumor Mass Effects (Local Compressions)**
*   **Headaches**: Due to increased intracranial pressure or local stretching of the dura.
*   **[[Visual field defects]]**: Classically **bitemporal hemianopia** due to compression of the [[optic chiasm]]. 
*   Enlargement of the blind spot.

**3. Systemic and Metabolic Complications**
*   **Glucose intolerance** or frank [[diabetes mellitus]] (due to the anti-insulin effects of growth hormone).
*   **[[Cardiovascular Diseases|Hypertension]]**.

*Mnemonic to remember the core features of GH Excess:*
**"C-BIG-T"**
*   **C**oarse facial features
*   **B**lood pressure elevated (Hypertension) / **B**itemporal hemianopia
*   **I**ntolerance to glucose
*   **G**rowth of hands, feet, and jaw (Prognathism)
*   **T**umor in pituitary / **T**ongue enlargement 

---

> [!warning] Diagram Alert
> Algorithm for the diagnostic workup and confirmation of Growth Hormone Excess in a child presenting with accelerated linear growth or acromegalic features

### Diagnostic Evaluation

Evaluation requires screening, confirmatory testing, and localization of the source.

**1. Biochemical Assays**
*   **Insulin-like growth factor-1 (IGF-1)**: This is the **best screening test** for growth hormone excess. Unlike GH, which is secreted in a pulsatile manner, IGF-1 levels are stable throughout the day and accurately reflect integrated GH secretion.
*   **Oral glucose tolerance test (OGTT)**: This is the **gold standard confirmatory test** for GH hypersecretion. 
    *   *Procedure*: Give oral glucose load (1.75 g/kg up to a maximum of 75 g).
    *   *Interpretation*: Failure of the serum GH level to suppress below **10 mIU/L** confirms the diagnosis.

**2. Imaging Studies**
*   **Magnetic resonance imaging (MRI) of the brain**: Targeted at the [[pituitary gland]] and Adrenal Gland to confirm the presence, size, and extent of the [[pituitary adenoma]].
*   **X-ray for skeletal maturation**: To assess bone age and evaluate epiphyseal fusion status.

**3. Ancillary Investigations**
To rule out concurrent hypopituitarism (due to tumor compression) or co-secretion, evaluate other pituitary axes:
*   [[Thyroid hormones]]
*   Sex steroids ([[testosterone]], oestradiol)
*   Luteinizing hormone (LH) and Follicle-stimulating hormone (FSH)
*   [[Prolactin]]
*   17α-hydroxyprogesterone (17α-OHP)
*   Karyotyping (if syndromic associations are suspected).

| Test Type | Specific Investigation | Purpose/Finding |
| :--- | :--- | :--- |
| **Screening** | Serum IGF-1 | Markedly elevated; reflects overall GH tissue effect |
| **Confirmatory** | Oral glucose tolerance test | GH fails to suppress < 10 mIU/L |
| **Localization** | Brain MRI (Pituitary focus) | Visualizes pituitary microadenoma or macroadenoma |
| **Skeletal** | Hand/Wrist X-ray | Assesses bone age and epiphyseal fusion |

---

### Management 

The primary goal of therapy is to remove the tumor, normalize GH and IGF-1 levels, and relieve any compressive local symptoms.

**1. Surgical Management**
*   **Trans-sphenoidal surgery**: The treatment of choice for a GH-secreting pituitary tumor. Removing the adenoma often leads to rapid normalization of hormone levels and relieves optic compression.

**2. Medical Management**
Medical therapy is generally used if surgery is contraindicated, incomplete, or fails to normalize GH levels.
*   **Somatostatin analogs**: E.g., **Octreotide** (long-acting). These directly inhibit pituitary GH secretion.
*   **Growth hormone receptor antagonists**: E.g., **Pegvisomant**. It blocks the action of GH at the peripheral receptor level, preventing the production of IGF-1.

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
