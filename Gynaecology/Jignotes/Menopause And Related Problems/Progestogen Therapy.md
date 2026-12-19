---
status: pending
tags: []
subject: Gynaecology
topic: Menopause And Related Problems
up: 51
---


# Progestogen Therapy in Menopause

**Progestogen therapy** is a critical component of [[hormone replacement therapy]] (HRT) for women with an intact uterus. While [[estrogen]] is the primary agent for relieving vasomotor symptoms, the addition of a progestogen is mandatory to prevent estrogen-induced proliferation of the endometrium.

### Rationale for Progestogen Use

In women with an intact [[uterus]], systemic administration of *unopposed estrogen* leads to a dose-dependent increased risk of [[endometrial hyperplasia]] and [[endometrial cancer]].
*   **Mechanism:** Progestogens counteract the proliferative effect of estrogen on the endometrium by:
    *   Reducing the number of estrogen receptors.
    *   Inducing the conversion of estradiol to the less active estrone.
    *   Stimulating stromal edema and cellular decidualization, eventually leading to endometrial atrophy.
*   **Standard of Care:** Combination **Estrogen-Progestin Therapy (EPT)** is recommended for all menopausal women with a uterus to prevent endometrial malignancy.

---

### Classification of Progestogens

Progestogens include both natural progesterone and synthetic progestins. They differ in their affinity for estrogen, androgen, and mineralocorticoid receptors.

#### 1. Bioidentical Progesterone
*   **Micronized Progesterone** (e.g., Prometrium):
    *   Structurally identical to ovarian progesterone.
    *   **Lipid Profile:** According to the **PEPI Trial** (Postmenopausal Estrogen/Progestin Interventions), micronized progesterone spares the beneficial increase in [[High Density Lipoprotein|high-density lipoprotein]] (HDL) caused by estrogen, unlike synthetic progestins which blunt this effect.
    *   **Side Effects:** Fewer mood and physical side effects compared to MPA. May cause drowsiness; usually taken at bedtime.

#### 2. Synthetic Progestins
*   **Medroxyprogesterone Acetate (MPA):**
    *   Nonbioidentical.
    *   Most studied in the **Women's Health Initiative (WHI)**.
    *   Associated with adverse lipid changes (decreases HDL) and potentially higher cardiovascular risk compared to micronized progesterone.
*   **19-Nortestosterone Derivatives:**
    *   Examples: Norethindrone, Norgestrel, Levonorgestrel.
    *   More androgenic properties.
*   **Newer Generation Progestins:**
    *   **Drospirenone:** Derived from spironolactone. Has antimineralocorticoid properties (may lower blood pressure) and antiandrogenic properties.
    *   **Dienogest:** Combined with estradiol valerate.

> **Note on Compounded Creams:** Topical progesterone creams or wild yam extracts are **not** considered adequate to protect the uterus from estrogen-induced hyperplasia and should not be used as a substitute for standard progestogen therapy.

---

### Regimens for Administration

The method of administration depends on the patient's preference regarding menstrual bleeding.

| Regimen Type | Description | Bleeding Pattern | Indication |
| :--- | :--- | :--- | :--- |
| **Sequential (Cyclic) Combined** | Estrogen is taken daily. Progestogen is added for **12–14 days** each month. | Results in **predictable withdrawal bleeding** (like a period) after the progestin phase. | Preferred for women in early perimenopause who still have some ovarian function or prefer regular cycles. |
| **Continuous Combined** | Estrogen and a lower dose of progestogen are both taken **daily**. | Aim is **amenorrhea**. Irregular spotting/bleeding is common in the first 6–12 months, followed by atrophy and no bleeding. | Preferred for postmenopausal women who wish to avoid menstruation. |
| **Intrauterine Delivery** | Levonorgestrel-releasing intrauterine system (LNG-IUS) releases progestin directly to the endometrium. | High rate of amenorrhea due to local endometrial suppression. | Excellent for women who require contraception or have heavy bleeding; minimizes systemic progestin side effects. |

> [!warning] Diagram Alert
> timeline showing sequential vs continuous combined HRT regimens. Sequential shows estrogen daily with progestin added days 1-14. Continuous shows both lines running parallel daily.

---

### Side Effects and Risks

Progestogens are often responsible for the "intolerable" side effects that lead to non-compliance with HRT.

#### Common Side Effects (PMS-like)
*   **Psychological:** Irritability, depression, mood swings.
*   **Physical:** Breast tenderness (mastalgia), bloating, fluid retention, weight gain, headache.
*   **Management:** Switching from cyclic to continuous (lower daily dose), changing the type (e.g., MPA to micronized progesterone), or using an intrauterine device may mitigate these effects.

#### Major Health Risks (Evidence from WHI)
*   **[[Breast Cancer]]:**
    *   The **WHI trial** demonstrated that the combination of Estrogen + Progestin (MPA) is associated with a small but significant increased risk of invasive breast cancer after 3-5 years of use.
    *   *Crucial Distinction:* This increased risk was **not** seen in the estrogen-only arm (women without a uterus). This suggests the progestogen component contributes to breast cancer risk in HRT users.
*   **Cardiovascular Disease:**
    *   MPA may antagonize the cardiovascular benefits of estrogen.
    *   The WHI study showed increased risks of coronary heart disease, stroke, and venous thromboembolism with combined therapy.

---

### Other Indications for Progestogens

Beyond menopause, progestogens are used for:
1.  **Abnormal Uterine Bleeding (AUB):** To stabilize the endometrium and treat anovulatory bleeding (e.g., [[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]]). Cyclic MPA or LNG-IUS are commonly used.
2.  **Endometrial Hyperplasia:** Progestins promote regression of hyperplasia without atypia.
3.  **[[Endometriosis]]:** Induces atrophy of endometrial implants. Options include oral progestins, DMPA, or LNG-IUS.
4.  **Secondary [[Amenorrhea]]:** Used in the "Progestin Challenge Test" to assess endogenous estrogen status and outflow tract patency.

---

### Mnemonic for Side Effects
**"WIMP"**
*   **W**eight gain/Water retention
*   **I**rritability (Mood changes)
*   **M**astalgia (Breast pain)
*   **P**rolonged bleeding (Breakthrough spotting)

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
