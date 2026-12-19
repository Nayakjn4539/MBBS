---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 309
---

# Hormonal Contraceptives

#### Mechanism of Action
The primary objective of hormonal contraceptives, particularly the combined oral contraceptive pill, is the prevention of pregnancy, largely achieved through the suppression of [[ovulation]].

*   **Central Negative Feedback:** Exogenously administered [[estrogen]] and progestin provide negative feedback to the Adrenal Gland and the [[pituitary gland]].
    *   **Role of Progestin:** Decreases the frequency of [[luteinizing hormone]] (LH) secretory pulses, which effectively blunts the midcycle [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] required to trigger ovulation. 
    *   **Role of Estrogen:** Blunts the release of [[follicle-stimulating hormone]] (FSH). 
    *   The synergistic effect of both hormones ensures that ovarian follicles fail to develop and rupture.
*   **Peripheral Effects:** 
    *   **Cervical Mucus:** Progestin thickens the cervical mucus, making it highly viscous and hostile to sperm penetration and transport.
    *   **Endometrium:** Alters the endometrial lining to make it unsuitable for the implantation of a fertilized ovum.
*   **Withdrawal Bleeding:** During the placebo week (when hormone pills are not taken), the withdrawal of progestin stimulates menstrual bleeding.

> [!warning] Diagram Alert
> Flowchart showing the negative feedback loop of exogenous estrogen and progestin on the hypothalamus and anterior pituitary, leading to decreased FSH and LH, and subsequent inhibition of ovulation

#### Types of Hormonal Contraceptives

**1. [[Combined Oral Contraceptives]] (COCs)**
*   Contain both an estrogen (e.g., ethinyl estradiol) and a progestin (e.g., levonorgestrel).

**2. [[Progestin-Only Pills]] (POPs or Minipills)**
*   Contain only progestin.
*   *Clinical Pearl:* These are the preferred oral option in older women (over age 35) who smoke, as they carry a lower risk of severe cardiovascular and thromboembolic adverse effects compared to estrogen-containing products.

**3. Long-Acting Reversible Contraceptives (LARC)**
*   **Transdermal Contraceptive Patch:** Typically contains a combination of a progestin (like norelgestromin) and ethinyl estradiol. It is applied once weekly for 3 weeks, followed by a one-week patch-free interval.
*   **Progestin Implants:** Subcutaneous devices (e.g., Norplant, containing 6 capsules of levonorgestrel) that provide long-term continuous release of hormones.
*   **[[Intrauterine Devices]] (IUDs):** Progestin-impregnated intrauterine inserts (containing levonorgestrel) act primarily locally on the endometrium and can remain effective for up to 5 years.

**4. [[Emergency Contraception]] (Postcoital Pills)**
Used to prevent pregnancy after unprotected intercourse.
*   **Levonorgestrel:** Administered as a 1.5 mg single dose or 0.15 mg taken as 2 tablets, 12 hours apart within 3 days (72 hours).
*   **Ulipristal acetate:** A selective progesterone receptor modulator (SPRM) given as a 30 mg single dose, highly effective if taken within 5 days.
*   **[[Corticosteroid Antagonists#Mifepristone|Mifepristone]] (RU-486):** A progesterone antagonist that prevents ovulation or detaches the blastocyst; it is also widely used in obstetrics and gynecology for the medical termination of pregnancy.

#### Adverse Effects

| Category | Common Side Effects | Severe Side Effects |
| :--- | :--- | :--- |
| **Estrogen-related** | Breast fullness, fluid retention, headache, nausea, increased blood pressure | Thromboembolism, [[thrombophlebitis]], [[Myocardial Infarction)\|myocardial infarction]], [[Stroke and Rheumatic Heart Disease\|stroke]] (highest risk in smokers over age 35) |
| **Progestin-related** | Depression, changes in libido, [[hirsutism]], acne | |

*   **Cancer Risk Profile:** 
    *   *Increased Risk:* The incidence of [[Carcinoma of Cervix|cervical cancer]] may be elevated. This is often attributed to behavioral factors, as women using hormonal contraceptives are less likely to use barrier methods, thereby increasing their exposure to [[Human Papilloma Virus|human papillomavirus]] (HPV).
    *   *Decreased Risk:* Oral contraceptives offer significant noncontraceptive health benefits, particularly a decreased risk of developing [[endometrial cancer]] and [[ovarian cancer]].

#### Contraindications
The use of estrogen-containing oral contraceptives is strictly contraindicated in patients with:
*   Cerebrovascular disease or thromboembolic disease
*   Estrogen-dependent neoplasms (e.g., [[breast cancer]])
*   Active [[Chronic Liver Disease|liver disease]]
*   Pregnancy

#### Drug Interactions
Certain medications can significantly impair the efficacy of hormonal contraceptives, leading to contraceptive failure and unwanted pregnancies.

*   **Cytochrome P450 Inducers:** Drugs that induce hepatic enzymes, specifically the CYP3A4 isoenzyme, accelerate the clearance of lipid-soluble contraceptive hormones regardless of the delivery system used (patch, ring, implants, or oral).
    *   *Examples:* [[Rifampin]], bosentan, and several antiseizure medications ([[phenytoin]], phenobarbital, [[carbamazepine]], [[topiramate]], [[oxcarbazepine]], [[rufinamide]], clobazam).
    *   *Mnemonic to remember major enzyme inducers:* **PCR** (**P**henytoin/Phenobarbital, **C**arbamazepine, **R**ifampin).
*   **Antibiotics:** Broad-spectrum antibiotics can alter the normal gastrointestinal flora. This prevents the cleavage of estrogen conjugates in the gut, thereby reducing the enterohepatic recycling of estrogen and diminishing the systemic effectiveness of the contraceptive. 
*   *Clinical Management:* Patients taking these interacting drugs should be advised of the potential interactions and instructed to utilize an alternate, non-hormonal barrier method of contraception during therapy.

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
