---
status: pending
tags: []
subject: Obstetrics
topic: Endocrinology In Relation To Reproduction
up: 44
---

### Changes in Endocrine Glands During Pregnancy

During pregnancy, profound anatomical, physiological, and biochemical adaptations occur within the maternal endocrine system to support fetal development, maintain the pregnancy, and prepare for parturition and lactation.

#### 1. [[Pituitary Gland]]
The maternal pituitary gland undergoes significant anatomical and physiological changes, primarily driven by hormonal feedback from the placenta and [[ovaries]].
*   **Size and Volume:** There is a gradual increase in maternal pituitary volume over the course of gestation. The volume increases by approximately 30% above the pre-gestational state, reaching a final weight of 660–760 mg.
*   **Anterior Pituitary:** 
    *   Elevated levels of [[estrogen]] during pregnancy stimulate the hypertrophy and hyperplasia of lactotrophic cells. 
    *   This cellular proliferation accounts for the progressive increase in maternal [[prolactin]] levels.
    *   Prolactin levels begin to rise significantly around 5–8 weeks of gestation and peak in the third trimester at concentrations of 100–400 ng/mL.
*   **Posterior Pituitary:**
    *   Secretes [[oxytocin]], which plays a crucial role in parturition and postpartum lactation.
    *   Interestingly, the circulating levels of [[antidiuretic hormone]] (also known as vasopressin) do not change significantly during pregnancy.

#### 2. [[Thyroid Gland]]
The thyroid gland undergoes critical functional alterations to meet the increased metabolic demands of the mother and the developing fetus.
*   **Protein Binding Changes:** Early in the first trimester, the production of [[thyroxine-binding globulin]] (TBG) increases. TBG levels reach their zenith at approximately 20 weeks of gestation and stabilize at roughly double the baseline values for the remainder of the pregnancy. This increase is driven by higher hepatic synthesis rates (due to estrogen stimulation) and lower metabolism rates (due to increased sialylation and glycosylation of the protein).
*   **Thyroid Hormones:**
    *   Due to the increased TBG, total serum [[thyroxine]] (T4) and [[triiodothyronine]] (T3) concentrations increase. Total T4 rises sharply beginning between 6 and 9 weeks and reaches a plateau at 18 weeks.
    *   The physiologically active *free* T4 levels only rise slightly, peaking in tandem with [[human chorionic gonadotropin]] (hCG) levels, and then return to a normal baseline.
*   **Fetal Dependence:** The fetus is entirely reliant on maternal thyroxine early in pregnancy. It crosses the placenta in small quantities because the fetal thyroid gland does not concentrate iodine until 10–12 weeks of gestation, and active fetal synthesis and secretion of thyroid hormone does not begin until approximately 20 weeks.

> [!warning] Diagram Alert
> Flowchart demonstrating the maternal hypothalamic-pituitary-thyroid axis changes during pregnancy, highlighting the stimulatory effect of estrogen on hepatic TBG synthesis and the TSH-like activity of hCG on the thyroid gland

#### 3. Adrenal Gland
Maternal adrenal gland adaptations are primarily centered around fluid/electrolyte balance and metabolic modulation.
*   **Renin-Angiotensin-Aldosterone System (RAAS):** Plasma levels of renin, angiotensin II, angiotensin 1-7, and [[aldosterone]] are substantively increased during normal pregnancy. 
*   **Mineralocorticoids:** Deoxycorticosterone (DOC), a highly potent mineralocorticoid, is remarkably increased during normal pregnancy. However, this massive increase results primarily from the peripheral conversion of plasma [[progesterone]] rather than direct, increased maternal adrenal secretion.
*   **Glucocorticoids:** Maternal plasma [[cortisol]] levels rise significantly, shifting from a nonpregnant baseline of 0–25 μg/dL to 12–50 μg/dL in the third trimester. The elevated free cortisol acts as a potent insulin antagonist, contributing to the metabolic shifts of pregnancy.

#### 4. [[Pancreas]] (Endocrine Function)
Pregnancy is inherently a diabetogenic state, putting significant stress on the endocrine pancreas.
*   **Insulin Resistance:** There is marked [[Metabolic Syndrome|insulin resistance]] during pregnancy, making it difficult to stabilize blood glucose. This resistance is maximum between 24 and 28 weeks of gestation.
*   **Hyperinsulinemia:** To ensure a continuous and adequate supply of glucose to the growing fetus, plasma [[insulin]] levels increase, resulting in a state of hyperinsulinemia.
*   **Hormonal Drivers:** The profound insulin antagonism is a combined effect of several hormones, most notably human placental lactogen (hPL) (which plays the main role), as well as estrogen, progesterone, and free cortisol.

#### 5. Ovary (Corpus Luteum)
The role of the ovary in endocrinology shifts dramatically over the course of the first trimester.
*   **Early Pregnancy:** The [[corpus luteum]] within the ovary is the primary source of progesterone required to maintain the pregnancy up until 7 weeks of gestation.
*   **Luteal-Placental Shift:** Between 8 and 10 weeks of gestation, a functional transition known as the luteal-placental shift occurs. 
*   **Late Pregnancy:** After 10 weeks, the placenta fully assumes the role of hormone production, and the corpus luteum regresses. 

---

### Summary of Major Endocrine Alterations

| Gland | Primary Hormone Altered | Direction of Change | Major Clinical/Physiological Impact |
| :--- | :--- | :--- | :--- |
| **Pituitary Gland** | Prolactin | Increased | Prepares breasts for lactation; driven by estrogen-induced lactotroph hyperplasia |
| **Thyroid Gland** | Total T4 & Total T3 | Increased | Mirrors the estrogen-induced increase in TBG; free hormone levels remain relatively stable |
| **Adrenal Gland** | Aldosterone & DOC | Increased | Promotes sodium and water retention to expand maternal blood volume |
| **Pancreas** | Insulin | Increased | Compensatory hyperinsulinemia occurs in response to placental-hormone-induced insulin resistance |
| **Ovary** | Progesterone | Peaks early, then taken over by placenta | Maintains the early decidual lining until the luteal-placental shift |

> *Mnemonic to remember the major hormones that increase and drive pregnancy changes:* 
> **"PITCH"** 
> **P**rolactin 
> **I**nsulin 
> **T**hyroxine (Total T4) 
> **C**ortisol 
> **H**uman placental lactogen (hPL)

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
