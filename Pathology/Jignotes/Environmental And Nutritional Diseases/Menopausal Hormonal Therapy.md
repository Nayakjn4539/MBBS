---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 320
---

# Menopausal Hormonal Therapy

### Menopausal Hormone Therapy (MHT)

Menopausal Hormone Therapy (MHT) involves the administration of hormones to alleviate symptoms associated with [[menopause]], such as hot flashes. Historically, early clinical studies suggested that MHT use in postmenopausal women could be highly beneficial, primarily to prevent or slow the progression of [[osteoporosis]] and to reduce the likelihood of [[Myocardial Infarction)|myocardial infarction]]. 

#### The Women's Health Initiative (WHI) Trial
In 2002, the medical community's understanding of MHT was drastically altered by the findings of the Women's Health Initiative, a large prospective placebo-controlled trial.
*   **Study Population:** Involved approximately 17,000 postmenopausal women.
*   **Regimen Administered:** A combination therapy utilizing [[estrogen]] (specifically, conjugated equine estrogens) and a synthetic progestin (medroxyprogesterone acetate).

#### Clinical Outcomes of Combination MHT
The WHI trial revealed that the risks of combination MHT often overshadowed the presumed benefits, leading to a paradigm shift in its prescription. 

| Clinical System / Disease | Effect of Combination MHT |
| :--- | :--- |
| **Bone Fractures** | Reduced incidence (protective against osteoporosis). |
| **[[Breast Cancer]]** | Increased risk (noted after 5 years of treatment). |
| **[[Stroke and Rheumatic Heart Disease\|Stroke]]** | Increased risk. |
| **[[Venous Thromboembolism]]** (VTE) | Increased risk of [[thrombosis]]. |
| **[[Atherosclerosis\|Coronary Heart Disease]]** | No effect on incidence (failed to show the previously presumed cardiovascular benefit). |

> *Mnemonic to remember the major adverse risks of combination MHT:* **B**reasts, **S**trokes, and **V**eins are **V**ery **S**ad **B**ecause of MHT ➔ **B**reast cancer, **S**troke, **V**enous thromboembolism.

> [!warning] Diagram Alert
> Flowchart detailing the clinical outcomes of the Women's Health Initiative trial on combination Menopausal Hormone Therapy, branching into observed benefits (reduced fractures) and adverse risks (breast cancer, stroke, VTE)

#### Current Consensus and Modifying Factors
The publication of the WHI findings led to a drastic decrease in the use of MHT (dropping from 22% to 4.7% by 2010). Interestingly, this decline was accompanied by an apparent drop in the incidence of newly diagnosed breast cancers.

However, subsequent reappraisals of the clinical data have shown that the risks and benefits of MHT are not absolute and can vary from patient to patient. The clinical effects of MHT depend heavily on the following variables:
1.  **Type of Hormone Regimen:** The risks differ significantly between combination estrogen-progestin therapy versus estrogen alone.
2.  **Patient Demographics:** The age and baseline risk factor status of the woman at the start of the treatment.
3.  **Duration:** The total length of time the patient remains on the treatment.
4.  **Pharmacologic Variables:** The specific hormone dose, formulation, and the route of administration utilized.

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
