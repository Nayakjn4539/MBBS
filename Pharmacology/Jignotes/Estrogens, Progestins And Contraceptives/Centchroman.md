---
status: pending
tags: []
subject: Pharmacology
topic: Estrogens, Progestins And Contraceptives
up: 315
---

# Centchroman

> _Note: The provided sources only mention Centchroman in the index. The following detailed notes are drawn from external medical knowledge for your independent verification._

### Centchroman (Ormeloxifene)

**Centchroman** (generic name: **Ormeloxifene**) is a non-steroidal, non-hormonal oral contraceptive and a **Selective Estrogen Receptor Modulator** (SERM). It was developed by the **Central Drug Research Institute** (CDRI) in Lucknow, India, and is popularly marketed under the brand names **Saheli** and **[[Family Planning Methods|Chhaya]]**.

#### Mechanism of Action

Unlike standard **combined oral contraceptive pills** (COCs) that primarily inhibit **[[ovulation]]**, **Centchroman** exerts its contraceptive effect through multiple peripheral mechanisms without disrupting the **hypothalamic-pituitary-ovarian axis**:

- **Estrogen Antagonism:** It acts as a potent competitive antagonist of estrogen in the **[[uterus]]** and **breast**, while having weak agonistic action on the **bone**.
- **Endometrial Asynchrony:** It causes a discrepancy between **ovulation** and the maturation of the **uterine endometrium**. By retarding endometrial proliferation, it renders the **endometrium** hostile and prevents the **[[implantation]]** of the fertilized **ovum** (blastocyst).
- **Tubal Transport:** It accelerates the transport of the **ovum** through the **[[fallopian tubes]]**.
- _Note:_ It does _not_ suppress **ovulation**.

> [!warning] Diagram Alert
> flowchart showing normal ovulation followed by altered tubal transport and failure of blastocyst implantation due to endometrial asynchrony caused by centchroman

#### Pharmacokinetics

- **Absorption:** Well absorbed orally.
- **Half-life:** Exceptionally long half-life of approximately **168 hours** (about 7 days), which allows for a highly convenient weekly dosing schedule.
- **Metabolism & Excretion:** Metabolized in the liver and excreted primarily via the feces.

#### Dosage and Administration for Contraception

- **Tablet Strength:** 30 mg.
- **Initiation:** The first pill is taken on the first day of the **[[menstrual cycle]]**.
- **Induction Phase:** One tablet (30 mg) _twice a week_ (e.g., Sunday and Wednesday) for the first 3 months (12 weeks).
- **Maintenance Phase:** One tablet (30 mg) _once a week_ (e.g., every Sunday) from the 4th month onwards.
- **Missed Pill Guideline:**
  - If delayed by _less than 7 days_, the pill should be taken immediately and the regular schedule resumed.
  - If delayed by _more than 7 days_, a backup method of **[[Human Immunodeficiency Virus#Contraception|contraception]]** (like condoms) should be used, and the twice-a-week schedule must be restarted.

#### Indications

1.  **Contraception** (Primary indication as a spacing method).
2.  **Dysfunctional uterine bleeding** (DUB) / **Menorrhagia**.
3.  **Mastalgia** and benign breast diseases like **[[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]]**.

#### Advantages over Standard Hormonal Contraceptives

| Feature                 | Centchroman                              | Standard [[Combined Oral Contraceptives]]  |
| :---------------------- | :--------------------------------------- | :----------------------------------------- |
| **Composition**         | Non-steroidal, non-hormonal              | Estrogen and Progestin                     |
| **Dosing Frequency**    | Weekly                                   | Daily                                      |
| **Effect on Lactation** | Safe (does not suppress milk production) | May suppress milk production               |
| **Cardiovascular Risk** | No risk of **thromboembolism**       | Increased risk of **thromboembolism**      |
| **Metabolic Effects**   | No weight gain, no fluid retention       | Weight gain, altered **[[Lipid Metabolism And Transport\|lipid profile]]** |

#### Adverse Effects

**Centchroman** is highly safe and well-tolerated, but it can cause a few side effects:

- **Delayed menstruation** / **Prolonged menstrual cycles** (This is the most common reason for discontinuation, occurring in about 8% of users).
- Mild nausea, headache, or mild fluid retention (very rare).

#### Contraindications

- **Polycystic ovarian disease** (PCOD).
- Recent history of **[[jaundice]]** or severe **hepatic impairment**.
- Severe **renal impairment**.
- Cervical hyperplasia or undiagnosed abnormal uterine bleeding.
- Known **[[tuberculosis]]** (due to potential drug interactions with anti-tubercular therapy reducing its efficacy).

#### Mnemonic to Remember Key Features of Centchroman

Remember the brand name **SAHELI**:

- **S** – **Selective Estrogen Receptor Modulator** (SERM) & **S**teroid-free.
- **A** – **Asynchrony** (Endometrial asynchrony prevents implantation).
- **H** – **Half-life** is long (168 hours).
- **E** – **Estrogen antagonist** (in the uterus and breast).
- **L** – **Lactation** safe (highly recommended for nursing mothers).
- **I** – **India** (indigenously developed by CDRI, India).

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
