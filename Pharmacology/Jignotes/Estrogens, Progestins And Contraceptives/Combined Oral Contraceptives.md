---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 310
---

# Combined Oral Contraceptives

### Composition
Combined Oral Contraceptives (COCs) are pharmacological preparations containing a combination of exogenous [[Estrogen]] and Progestin. They are considered one of the most effective spacing methods of contraception with typical use.

### Mechanism of Action
The contraceptive efficacy of COCs relies on the synergistic action of both hormonal components to manipulate the hypothalamic-pituitary-ovarian axis. 

*   **Suppression of Ovulation (Primary Mechanism):** Exogenously administered Estrogen provides negative feedback that blunts the release of [[Follicle-Stimulating Hormone]] (FSH) from the [[pituitary gland]]. Concurrently, the Progestin component inhibits the secretion of [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (LH). Together, these actions suppress the midcycle Luteinizing Hormone, thereby effectively preventing [[Ovulation]].
*   **Alteration of Cervical Mucus:** Progestin thickens the Cervical Mucus, creating a hostile environment that severely hampers the transport and penetration of sperm.
*   **Endometrial Changes:** The hormonal combination makes the Endometrium unsuitable for the implantation of a fertilized ovum.
*   **Menstrual Regulation:** The withdrawal of Progestin during the placebo week or pill-free interval stimulates controlled menstrual bleeding.

> [!warning] Diagram Alert
> Flowchart illustrating the negative feedback mechanism of exogenous estrogen and progestin on the hypothalamus and anterior pituitary, showing the subsequent inhibition of FSH and LH release and suppression of ovulation

### Practical Considerations & Dosage Rules
*   **Return to Fertility:** Following the discontinuation of COCs, a full return of fertility typically occurs within 1 to 2 months.
*   **Missed Pill Protocol:** 
    *   If a woman misses **one tablet**, she should take two tablets the next day and continue the rest of the pack as usual.
    *   If **more than two tablets** are missed, the treatment course should be interrupted, an alternative barrier method of contraception must be used, and the next course of pills should be initiated on the 5th day of the next bleeding cycle.
*   **Estrogen Dosing:** For most women, a pill containing 30 Âµg of Ethinylestradiol is sufficient for efficacy, but obese patients may require a 50 Âµg dose. A lower dose (20 Âµg) is appropriate for women over 40 years of age or those with cardiovascular risk factors.

### Adverse Effects
The specific adverse effects of Combined Oral Contraceptives are largely dependent on the specific compounds and the ratio of the hormonal combinations used. 

| Component | Common Adverse Effects |
| :--- | :--- |
| **Estrogen** | Breast fullness, fluid retention, headache, nausea, and elevated [[blood pressure]]. |
| **Progestin** | Depression, changes in libido, [[hirsutism]], and acne. |
| **Severe/Rare (Mainly Estrogen)** | Thromboembolism (deep vein thrombosis), [[thrombophlebitis]], [[Myocardial Infarction)\|myocardial infarction]], and [[Stroke and Rheumatic Heart Disease\|stroke]]. These risks are significantly higher in women over age 35 who smoke. |

*Note on Cancer Risk:* COCs are associated with an increased incidence of [[Hysterectomy|Cervical Cancer]]; however, this is primarily because women using COCs are less likely to use [[barrier methods]], increasing their exposure to [[Human Papilloma Virus|Human Papillomavirus]] (HPV). Conversely, COCs offer a protective effect by significantly decreasing the risk of [[Endometrial Cancer]] and [[Ovarian Cancer]].

### Contraindications
Before initiating COC therapy, it is crucial to assess the patient's medical history to rule out potential absolute and relative contraindications.

| Category | Conditions |
| :--- | :--- |
| **Absolute Contraindications** | Thromboembolic disease, coronary artery disease, cerebrovascular disease, active [[Chronic Liver Disease\|liver disease]] or hepatoma, estrogen-dependent neoplasms (e.g., [[breast cancer]], genital malignancy), pregnancy, [[porphyria]], and impending major surgery (pills should be stopped 4 weeks prior to avoid postoperative thromboembolism). |
| **Relative Contraindications** | [[Diabetes mellitus]] (control may be vitiated), obesity, smoking (especially heavy smoking >35 years of age), undiagnosed vaginal bleeding, and uterine leiomyoma. |

**Mnemonic for Absolute Contraindications of COCs: "THROMBOSIS"**
*   **T**hromboembolic history 
*   **H**epatoma / Hepatic (liver) disease active
*   **R**eproductive / Breast cancers (Estrogen-dependent)
*   **O**besity combined with Smoking > 35 yrs (Severe risk)
*   **M**yocardial Infarction / CAD
*   **B**loeding (undiagnosed vaginal)
*   **O**perations (impending major surgery)
*   **S**troke / Cerebrovascular disease
*   **I**n-utero (Pregnancy)
*   **S**ynthesis of Heme defects (Porphyria)

### Drug Interactions
Failure of Combined Oral Contraceptives can occur due to pharmacokinetic interactions with other concurrent medications:
*   **Enzyme Inducers:** Drugs that induce the Cytochrome P450 3A4 (CYP3A4) isoenzyme, such as [[Rifampin]], [[Phenytoin]], [[Phenobarbitone]], and Bosentan, significantly accelerate the metabolism of the hormones, rendering the oral contraceptives ineffective. 
*   **Antibiotics:** Broad-spectrum antibiotics can alter the normal gastrointestinal flora, which subsequently reduces the enterohepatic recycling of Estrogen, diminishing the effectiveness of the pill. Patients must be warned of this interaction and advised to use an alternative or additional barrier method of contraception during antibiotic therapy.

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
