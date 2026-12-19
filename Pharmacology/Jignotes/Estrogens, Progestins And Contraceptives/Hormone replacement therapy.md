---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 304
---

# Hormone replacement therapy

### Hormone Replacement Therapy (HRT) / Menopausal Hormone Therapy (MHT)

Hormone replacement therapy (HRT) involves the administration of synthetic or natural Functional Organization Of The Human Body And Control Of Internal Environment (primarily [[estrogens]] and [[progestins]]) to alleviate symptoms associated with [[menopause]] and to prevent long-term postmenopausal complications. 

#### Indications and Benefits
HRT is highly effective in managing the physiological changes resulting from declining [[estrogen]] levels. 

*   **Menopausal Symptoms**: 
    *   Promptly and almost completely relieves vasomotor symptoms (e.g., hot flushes/flashes).
    *   Improves sleep disturbances, body aches, and overall physical, mental, and sexual well-being.
    *   Mitigates perimenopausal depression, although the addition of a progestin to the regimen may sometimes nullify this specific benefit.
*   **Atrophic Changes**: 
    *   Arrests genital and dermal atrophic changes, thereby resolving vulval and urinary problems.
    *   **Clinical Pearl**: For isolated local symptoms (e.g., urogenital atrophy, [[dyspareunia]]), the vaginal application of estrogen (like conjugated estrogens vaginal cream) is highly effective and generally preferred over systemic therapy.
*   **[[Osteoporosis]] and Bone Fractures**: 
    *   Restores calcium balance, prevents further bone loss, and reduces excess fracture risk.
    *   Should ideally be initiated before significant bone loss has occurred.
    *   *Note*: Accelerated bone loss resumes once HRT is discontinued.

#### Risks and Adverse Effects
The landmark **Women's Health Initiative (WHI)** study provided significant insights into the long-term risks associated with HRT, leading to boxed warnings against using combined HRT for the prevention of [[Vascular Dementia|dementia]] and [[Cardiovascular Diseases|cardiovascular disease]].

**Risks of Estrogen + Progestin Combination Therapy:**
*   Slightly increased risk of [[breast cancer]], heart attack ([[Myocardial Infarction)|myocardial infarction]]), [[Stroke and Rheumatic Heart Disease|stroke]], and [[venous thromboembolism]] (VTE).
*   *Benefits seen*: Fewer hip fractures and a lower occurrence of colon cancer.

**Risks of Estrogen-Alone Therapy:**
*   Increased risk of stroke and blood clots in the legs.
*   *Benefits seen*: Fewer hip fractures.
*   *Note*: Shows no significant effect on the incidence of breast cancer, heart attacks, or [[colorectal cancer]]. However, unopposed estrogen increases the risk of [[endometrial cancer]] in women with an intact uterus (hence why progestin is added).

#### Pharmacological Regimens
1.  **Estrogen Alone**: Typically prescribed only for women who have undergone a [[hysterectomy]].
2.  **Estrogen + Progestin**: Mandatory for women with an intact uterus to prevent estrogen-induced [[endometrial hyperplasia]] and endometrial cancer.
3.  **Experimental/Newer Approaches**: Combinations of a pure estrogen agonist (e.g., [[Cholesterol to steroid hormones\|estradiol]]) with a **Selective Estrogen Receptor Modulator (SERM)**. The goal is to obtain beneficial agonist actions (prevention of hot flushes and bone loss) while the SERM provides antagonist activity in the breast and endometrium without crossing the Blood-Brain Barrier to trigger hot flushes.

#### Non-Hormonal Alternatives for Vasomotor Symptoms
For patients with contraindications to HRT (e.g., history of estrogen-dependent tumors or severe thromboembolic disease), alternative non-hormonal agents can be used to manage vasomotor symptoms:
*   **Clonidine**: An α2-adrenergic agonist.
*   **Veralipride**: A dopamine antagonist.
*   **Propranolol**: A beta-blocker useful in overcoming menopause-associated palpitations.
*   **[[Selective serotonin reuptake inhibitors]] (SSRIs)**: Drugs like [[fluoxetine]] or [[sertraline]] can successfully reduce the frequency and severity of hot flushes.

> **Mnemonic for HRT Risks vs Benefits:** **"CHEST"**
> **C** - **C**ardiovascular risks increased (Stroke, MI)
> **H** - **H**ip fractures reduced
> **E** - **E**ndometrial cancer risk (if unopposed estrogen is used)
> **S** - **S**ystemic thromboembolism (VTE/DVT risk)
> **T** - **T**umors (Increased risk of breast cancer with combined therapy)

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
