---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 298
---

# Synthetic Estrogens

### Rationale for Synthetic Estrogens
[[Natural estrogens]], such as [[Cholesterol to steroid hormones|estradiol]], estrone, and estriol, are largely inactive when administered orally and have a very short duration of action due to their rapid first-pass metabolism in the liver. To overcome these pharmacokinetic limitations, both steroidal and nonsteroidal synthetic estrogens have been developed, which possess higher oral bioavailability and a longer plasma half-life.

### Classification of Synthetic Estrogens
Synthetic estrogens are broadly categorized based on their chemical structure into steroidal and non-steroidal compounds, as well as their route of administration.

**Steroidal Synthetic Estrogens**
*   **Oral/Systemic:** Ethinyl estradiol, Mestranol.
*   **Injectable Esters (Long-acting):** Estradiol valerate, Estradiol cypionate.

**Nonsteroidal Synthetic Estrogens**
*   **Systemic:** Diethylstilbestrol (DES), Stilbestrol.
*   **Topical:** Dienestrol.

> [!warning] Diagram Alert
> Flowchart classifying natural vs. synthetic estrogens, further branching into steroidal and nonsteroidal synthetic compounds with examples

### Mechanism of Action
Like all steroid hormones, synthetic estrogens act by diffusing across the cell membrane and binding to intracellular nuclear receptors. 
*   They specifically target two subtypes of estrogen receptors: **ERÎ±** and **ERÎ²**. 
*   **ERÎ±** is predominantly distributed in the female reproductive tract, breast tissue, [[blood vessels]], and the Adrenal Gland.
*   **ERÎ²** is primarily located in the [[ovaries]] and [[prostate gland]].
*   Upon binding, the receptor-ligand complex functions as a ligand-activated transcription factor, migrating to the nucleus to regulate target gene transcription, thus mediating long-term cellular effects.

### Clinical Indications
Synthetic estrogens have a wide range of therapeutic applications in modern medicine.

| Clinical Indication | Details & Drug Examples |
| :--- | :--- |
| **Hormonal Contraception** | Primarily ethinyl estradiol or mestranol are combined with a progestin in [[oral contraceptive pills]] to inhibit ovulation via negative feedback on gonadotropin release. |
| **Menopause Hormone Therapy** | Used to manage postmenopausal syndrome symptoms such as vasomotor symptoms (hot flushes) and prevent [[osteoporosis]]. |
| **Gender Transition Therapy** | Formulations like estradiol valerate or estradiol cypionate (5-10 mg IM every 2 weeks) are used in male-to-female transitions to suppress endogenous androgen production and induce feminizing effects. |
| **Menstrual Disorders** | Management of dysmenorrhoea and dysfunctional uterine bleeding. |
| **Prostate Carcinoma** | High doses can be used for the palliative treatment of advanced prostate cancer due to their antiandrogenic feedback mechanisms. |
| **Senile Vaginitis** | Topical synthetic preparations (e.g., dienestrol) are used to restore mucosal integrity in the [[vagina]]. |

**Mnemonic for Clinical Uses of Estrogens:** **CHAMP**
*   **C**ontraception
*   **H**ormone Replacement Therapy (Menopause)
*   **A**ndrogen-dependent tumors (Prostate Carcinoma)
*   **M**enstrual disorders (Dysmenorrhoea, DUB)
*   **P**hysical Transition (Male-to-female gender transition)

### Adverse Effects and Complications
The use of synthetic estrogens, particularly in high doses or prolonged durations, carries significant risks:
*   **Cardiovascular & Hematological:** Increased risk of thromboembolism, [[deep vein thrombosis]], and [[Stroke and Rheumatic Heart Disease|stroke]].
*   **Oncological:** Prolonged use of unopposed estrogens increases the incidence of [[endometrial cancer]] and [[breast cancer]].
*   **Gastrointestinal & Hepatic:** Nausea, vomiting, and cholestasis/fatty liver disease (often associated with oral routes due to first-pass effects).
*   **Dermatological & Physical:** [[Melasma|Chloasma]] (hyperpigmentation), mastalgia (breast tenderness), and fluid retention.
*   **Teratogenicity:** Usage during pregnancy can lead to severe congenital defects (e.g., Diethylstilbestrol is a known human teratogen).

### Contraindications
*   Undiagnosed vaginal bleeding.
*   History of thromboembolic disease or stroke.
*   Estrogen-dependent neoplasms (e.g., Estrogen receptor positive breast carcinoma).
*   Active [[Chronic Liver Disease|liver disease]].
*   Pregnancy.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
