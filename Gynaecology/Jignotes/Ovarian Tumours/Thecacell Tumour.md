---
status: pending
tags: []
subject: Gynaecology
topic: Ovarian Tumours
up: 291
---
# Thecacell Tumour

# Theca Cell Tumour (Thecoma)

Thecoma, also known as a **Theca Cell Tumor**, is a benign ovarian neoplasm belonging to the category of **Sex Cord-Stromal Tumors**. These are functioning tumors derived from the ovarian stroma (mesenchyme) and are distinct due to their lipid content and hormonal activity.

### Classification and Incidence
*   **Group:** Sex cord-stromal tumors.
*   **Nature:** Almost invariably **benign**. Malignant thecomas are extremely rare.
*   **Laterality:** **Unilateral** in >95% of cases.
*   **Age Group:** Predominantly affects **postmenopausal women** (mean age >50 years).

### Pathogenesis and Hormonal Activity
*   **Origin:** Derived from the **ovarian stroma** (theca cells).
*   **Function:** They are **hormonally active tumors**.
    *   **Estrogen:** The vast majority secrete **estrogen** (feminizing tumor).
    *   **Androgen:** Rarely, they may secrete androgens (virilizing), causing hirsutism or virilization, usually due to luteinization of the stromal cells (Luteinized Thecoma).

### Pathology

#### Gross Appearance
*   **Consistency:** Solid, firm, and mobile.
*   **Color:** The cut surface is characteristically **yellow or orange**.
*   **Reason for Color:** The yellow hue is due to the abundance of intracellular **lipid** material.
*   **Capsule:** Usually intact.

> [!warning] Diagram Alert
> Gross pathology of an ovarian thecoma showing a solid tumor with a bright yellow cut surface due to lipid content

#### Microscopic Features
*   **Cell Type:** Composed of bundles of broad **spindle cells** or ovoid cells.
*   **Cytoplasm:** Pale, vacuolated cytoplasm rich in **lipid droplets**.
*   **Hyaline Plaques:** Presence of hyaline bands or plaques is common.
*   **Reticulin Stain:** Reticulin fibers surround individual cells (pericellular pattern), distinguishing them from [[Granulosa cell tumours#Granulosa Cell Tumors|Granulosa cell tumors]] where reticulin surrounds groups of cells.

### Clinical Features
The clinical presentation is primarily due to the **estrogenic effects** of the tumor or the mass effect.

1.  **Menstrual Irregularities:**
    *   **Postmenopausal Bleeding (PMB):** This is the most specific and common complaint due to estrogenic stimulation of the atrophic endometrium.
    *   **Menorrhagia:** In premenopausal women (less common), it may cause heavy menstrual bleeding or irregular cycles.

2.  **Associated Endometrial Pathology (Due to unopposed Estrogen):**
    *   **[[Endometrial Hyperplasia]]:** Proliferation of the endometrium.
    *   **Endometrial Carcinoma:** Approximately **15–20%** of estrogen-secreting tumors (like thecomas and granulosa cell tumors) are associated with concurrent endometrial adenocarcinoma.
        *   This phenomenon is part of **Corpus Cancer Syndrome** (Assoc. with Obesity, Diabetes, Hypertension).

3.  **Mass Effects:**
    *   Pelvic pain or heaviness.
    *   Abdominal distension.
    *   Ascites may be present.

4.  **Meigs' Syndrome:**
    *   Triad of **Benign Ovarian Tumor (Fibroma/Thecoma) + Ascites + Pleural Effusion**.
    *   While classically associated with [[Ovarian Fibroma]], it can occur with Thecomas.
    *   Fluid resolves after removal of the tumor.

### Diagnosis
1.  **Ultrasound (USG):**
    *   Appears as a solid, hypoechoic ovarian mass with acoustic shadowing (similar to fibroma).
    *   *Differential Diagnosis:* Pedunculated subserous fibroid.
2.  **Endometrial Sampling:**
    *   Mandatory in postmenopausal women with a pelvic mass and bleeding to rule out co-existing endometrial cancer.
3.  **Tumor Markers:**
    *   **[[Inhibin]] (A and B):** Elevated in sex cord-stromal tumors (Granulosa cell tumors and Thecomas).
    *   **CA-125:** Usually normal or mildly elevated (if ascites is present).

### Treatment
Treatment is surgical and depends on the patient's age and fertility desire.

| Patient Profile | Surgical Management |
| :--- | :--- |
| **Postmenopausal / Perimenopausal** (Most Common) | **Total Abdominal Hysterectomy + Bilateral Salpingo-oophorectomy (TAH + BSO)**. <br> *Rationale:* Removes the tumor and the target organ (uterus) at risk for endometrial cancer. |
| **Young Women** (Desiring Fertility) | **Unilateral Salpingo-oophorectomy**. <br> *Rationale:* Tumor is almost always unilateral and benign. Endometrial curettage should be done to rule out endometrial pathology. |

**Important:** Conservative surgery (Ovarian Cystectomy) is generally **not** done for solid ovarian tumors; oophorectomy is preferred.

### Prognosis
*   **Benign Course:** The prognosis is **excellent** as the tumor is benign.
*   **Malignancy Risk:** Malignant transformation is extremely rare (<1%).
*   **Recurrence:** Rare after surgical removal.

---
### Mnemonic for Thecoma: **THECA**
*   **T** - **T**umor markers (Inhibin)
*   **H** - **H**yperestrogenism (Causes PMB, Endometrial Ca)
*   **E** - **E**xcellent prognosis (Benign)
*   **C** - **C**olor is **Yellow** (Lipid)
*   **A** - **A**ssociated with **A**scites (Meigs' syndrome)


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
