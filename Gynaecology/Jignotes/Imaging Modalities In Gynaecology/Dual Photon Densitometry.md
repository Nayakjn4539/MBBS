---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 332
---
# Dual Photon Densitometry

### Bone Densitometry (Dual-Energy X-ray Absorptiometry)

**Dual Photon Densitometry** (historically referred to as Dual Photon Absorptiometry or DPA) has largely been replaced in modern gynecological practice by **Dual-Energy X-ray Absorptiometry (DEXA or DXA)**. The provided medical texts focus on DEXA as the standard imaging modality for assessing Bone Mineral Density (BMD).

### Overview
Dual-Energy X-ray Absorptiometry (DEXA) is the gold standard imaging technique used to quantify Bone Mineral Density. It is a crucial tool in gynecology for evaluating the skeletal health of women, particularly those at risk for bone loss due to hormonal changes.

### Mechanism
*   **Principle:** Uses two X-ray beams with different energy levels.
*   **Differentiation:** Soft tissue absorption is subtracted, allowing for the precise measurement of bone density.
*   **Sites Scanned:** Typically measures density at the **lumbar spine** and **hip** (femoral neck).

### Indications in Gynecology
DEXA scanning is indicated for women with conditions associated with prolonged **Hypoestrogenism**, which accelerates bone resorption.

#### 1. Menopause and Postmenopause
*   **Screening:** Recommended for all women aged **65 years and older** regardless of risk factors.
*   **Postmenopausal women < 65 years:** Indicated if they have one or more risk factors for Osteoporotic Fracture (e.g., previous fracture, low body weight, smoking).
*   **Monitoring:** Used to assess the efficacy of interventions such as **[[Hormone Replacement Therapy]] (HRT)**, bisphosphonates, or lifestyle modifications in preventing bone loss.

#### 2. Amenorrhea and Hypoestrogenic States
*   **Primary Ovarian Insufficiency (POI):** Women with POI (menopause before age 40) are at significant risk for low bone density and should be screened.
*   **Hypothalamic Amenorrhea:** Conditions such as **[[Anorexia Nervosa]]** or exercise-induced amenorrhea lead to long-term estrogen deficiency. A DEXA scan is necessary to determine if bone mineral density has been compromised.
    *   *Note:* In patients with long-term hypoestrogenism, early evaluation is critical to prevent irreversible bone loss.

#### 3. Hyperprolactinemia
*   Hyperprolactinemia-induced estrogen deficiency is a major factor in the development of **Osteopenia**.
*   Women with amenorrhea or irregular menses due to elevated prolactin should be evaluated for bone density issues.

### Interpretation of Results
The DEXA scan provides T-scores and Z-scores to categorize bone density:

| Category | T-Score | Definition |
| :--- | :--- | :--- |
| **Normal** | ≥ -1.0 | Bone density is within 1 SD of a young healthy adult. |
| **Osteopenia** | -1.0 to -2.5 | Low bone mass; increased risk of fracture. |
| **[[Osteoporosis]]** | ≤ -2.5 | Significantly low bone mass; high risk of fracture. |

*   **Z-Score:** Compares the patient's BMD to an age-matched population (used more often in premenopausal women and adolescents).

### Fracture Risk Assessment
*   **FRAX Tool**: The World Health Organization's Fracture Risk Assessment Tool (FRAX) integrates clinical risk factors with BMD at the femoral neck to calculate the 10-year probability of a hip fracture or a major osteoporotic fracture.

### Management Implications
*   **Lifestyle Modification:** Results guide counseling on weight-bearing exercise, calcium (1200 mg/day for women >50), and Vitamin D supplementation.
*   **Pharmacotherapy:** A diagnosis of osteoporosis or high fracture risk may necessitate treatment with bisphosphonates, SERMs (e.g., Raloxifene), or **Hormone Replacement Therapy** depending on the patient's age and profile.

---
> [!warning] Diagram Alert
> Flowchart depicting the algorithm for screening for osteoporosis in postmenopausal women, branching based on age (<65 vs >65) and presence of risk factors.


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
