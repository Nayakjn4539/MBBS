---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 311
---

# Progestin-only Pills

### Progestin-only Pills (POPs)

Also known as the Mini-pill, these are [[Hormonal Contraceptives]] containing only synthetic [[Progestins]] and completely lack an [[Estrogen]] component. 

#### Mechanism of Action
While Combined Oral Contraceptive Pills primarily act by inhibiting [[Ovulation]], Hormonal Contraceptives utilize multiple physiological barriers to prevent pregnancy. Progestin-only Pills rely predominantly on the following mechanisms:
*   **Primary Action:** Causes profound thickening of the Cervical Mucus, making it highly viscous and hostile to Sperm Penetration.
*   **Secondary Action:** Induces changes in the Endometrium, rendering it atrophic and making it unsuitable for the [[Implantation]] of a fertilized ovum.
*   **Tertiary Action:** Causes variable inhibition of Ovulation by suppressing the [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] peak (this effect is less consistent compared to combined estrogen-progestin pills).

> [!warning] Diagram Alert
> flowchart showing the tri fold mechanism of action of progestin only pills on cervical mucus endometrium and the hypothalamic pituitary ovarian axis

#### Indications and Clinical Uses
POPs are the preferred choice of [[Human Immunodeficiency Virus#Contraception|Contraception]] for women who have absolute or relative contraindications to Estrogen therapy. 
*   **Lactating Women:** Does not interfere with [[Prolactin]] or suppress breast milk production.
*   **History of Thromboembolism:** The risk of Thromboembolism and vascular complications is primarily driven by the Estrogen component of oral contraceptive pills. Therefore, POPs are a safe alternative for patients with a prior history of [[Deep Vein Thrombosis]] or Pulmonary Embolism.
*   **Cardiovascular Risk Factors:** Safe for women with uncontrolled [[Cardiovascular Diseases|Hypertension]], ischemic heart disease, or older women (>35 years) who are heavy smokers.

#### Pharmacokinetics and Adverse Effects
*   **Altered Gastrointestinal Motility:** Raised systemic [[Progesterone]] and Progestin levels can prolong gastric emptying time and reduce overall gut motility, which may slightly delay the absorption of co-administered drugs.
*   **Breakthrough Bleeding:** The most common side effect is unpredictable, irregular Menstrual Bleeding or intermenstrual spotting.
*   **Strict Compliance Required:** The pill must be taken at the exact same time every day. A delay of just a few hours can significantly compromise the cervical mucus barrier and require backup Contraception.

#### Important Drug Interactions
Several medications increase the systemic metabolism of Hormonal Contraceptives, potentially rendering them ineffective and leading to contraceptive failure.
*   **Antiepileptic Drugs:** Drugs such as [[Phenytoin]], [[Phenobarbitone]], [[Carbamazepine]], [[Topiramate]], and [[Oxcarbazepine]] are potent Microsomal Enzyme Inducers that rapidly clear progestins from the body.
*   **Antimycobacterials:** [[Rifampicin]] also induces hepatic enzymes and causes oral contraceptive failure. 
*   *Clinical Pearl:* Women of childbearing potential on these medications require non-hormonal barrier methods or significant adjustments in their contraceptive planning to prevent unwanted pregnancy.

### Comparison Table: Progestin-only Pills vs. [[Combined Oral Contraceptives]]

| Feature | Progestin-only Pills (Mini-pill) | Combined Oral Contraceptives |
| :--- | :--- | :--- |
| **Active Hormones** | Progestin only | Estrogen and Progestin |
| **Primary Contraceptive Mechanism** | Thickens Cervical Mucus | Inhibits Ovulation |
| **Thromboembolic Risk** | Negligible | Increased |
| **Use in Lactation** | Safe (First-line choice) | Contraindicated (Decreases milk supply) |
| **Bleeding Pattern** | Irregular / Breakthrough Bleeding | Regular withdrawal bleeding |

#### Memorization Aid
**Mnemonic for Indications of POPs:**
Remember **"MINI"** for the Mini-pill!
*   **M** - **M**others who are lactating (Breastfeeding safe)
*   **I** - **I**ntolerant to Estrogen (History of DVT/PE)
*   **N** - **N**otable cardiovascular risks (Uncontrolled Hypertension, Smokers > 35)
*   **I** - **I**rregular bleeding (Reminds you of its main side effect!)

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
