---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 257
---

# Write in detail on Injectable contraceptives and their

### Injectable Contraceptives

Injectable contraceptives are highly effective, reversible, long-acting depot formulations primarily used for spacing pregnancies. They are administered at specified intervals and slowly release hormones into the bloodstream to prevent conception.

#### 1. Classification and Types 
Injectable contraceptives are broadly classified into two categories: **Progestogen-only injectables** and **Combined injectables**.

| Classification | Formulation (Brand Name) | Composition | Dose & Route | Frequency |
| :--- | :--- | :--- | :--- | :--- |
| **Progestogen-only** | **DMPA** (*Depo-Provera, Antara*) | Depot Medroxyprogesterone Acetate | 150 mg, Deep IM | Every 3 months |
| | **DMPA-SC** (*depo-subQ provera 104*) | Depot Medroxyprogesterone Acetate | 104 mg, Subcutaneous | Every 3 months |
| | **NET-EN** (*Noristerat*) | Norethisterone Enantate | 200 mg, Deep IM | Every 2 months |
| **Combined** | **Cyclofem / Lunelle** | DMPA 25 mg + Estradiol cypionate 5 mg | 0.5 ml, Deep IM | Monthly |
| | **Mesigyna** | NET-EN 50 mg + Estradiol valerate 5 mg | 0.5 ml, Deep IM | Monthly |

**

#### 2. Mechanism of Action
Progestogen-only injectables work through a classic triad of physiological alterations:
1. **Suppression of Ovulation:** Blocks the mid-cycle LH surge, preventing the release of the ovum.
2. **Cervical Mucus Alteration:** Renders the cervical mucus thick, viscous, and scanty, making it impenetrable to spermatozoa.
3. **Endometrial Atrophy:** Induces a thin, atrophic endometrium that is highly unfavorable for the implantation of a fertilized ovum.

> [!warning] Diagram Alert
> Flowchart illustrating the 3-fold Mechanism of Action of Progestin-only Injectable Contraceptives on the Hypothalamic-Pituitary-Ovarian Axis, Cervix, and Endometrium

#### 3. Administration and Timing
*   **Initial Dose:** Given during the **first 5 days of the menstrual cycle** to confidently rule out a pre-existing pregnancy.
*   **Post-partum:** Can be safely initiated 6 weeks post-partum in breastfeeding mothers (as it does not suppress lactation) or immediately post-partum in non-breastfeeding mothers.
*   **Injection Technique:** Deep intramuscular injection into the gluteus maximus or deltoid. **_Crucial:_** The injection site must *never* be massaged after administration, as it accelerates drug absorption and reduces the depot effect.
*   **Window Period:** A grace period of 2 weeks early or up to 4 weeks late is acceptable for the next scheduled dose of DMPA without requiring backup contraception.

#### 4. Advantages
*   **Highly Effective:** Pearl index is around 0.3 - 0.4 per 100 woman-years (almost 99.7% effective).
*   **Convenience & Privacy:** Requires infrequent administration (once every 3 months for DMPA), eliminating the need for daily motivation (unlike oral pills).
*   **Lactation Safe:** Does not interfere with the quantity or quality of breast milk.
*   **Non-Contraceptive Benefits:** May improve premenstrual syndrome (PMS), depression, and symptoms of endometriosis. Decreases menstrual cramping and overall blood loss.

#### 5. Disadvantages and Side Effects
**Mnemonic to remember side effects:** **"WAIT"**
*   **W**eight gain: Some women gain weight over time.
*   **A**menorrhea: Very common; about half of the users stop having periods completely after prolonged use (6-8 months).
*   **I**rregular bleeding: Frequent spotting or unpredictable, prolonged bleeding episodes, especially during the first few months.
*   **T**ime delay to fertility: Return of fertility is significantly delayed by 4 to 8 months (average 5.5 months) after the last dose.

*Note: Prolonged use may lead to a temporary lowering of estrogen levels, causing mild bone density loss.*

#### 6. Contraindications
Screening for contraindications is vital before initiating injectable contraceptives. 

**Mnemonic to remember Absolute Contraindications:** **"Pregnant Bears Usually Love Honey"**
*   **P**regnancy (Confirmed or suspected)
*   **B**reast cancer or genital tract malignancies
*   **U**ndiagnosed abnormal vaginal/uterine bleeding
*   **L**iver disease (Severe cirrhosis, active viral hepatitis, or liver tumors)
*   **H**ypertension (Severe: Systolic >160 mm Hg or Diastolic >100 mm Hg) and **H**eart/Vascular diseases (history of stroke, myocardial infarction, current deep vein thrombosis).

*Relative Contraindications / Precautions:*
*   Severe diabetes with vascular complications.
*   Adolescents or older females at high risk for osteoporotic bone loss.
*   *For Combined Injectable Contraceptives (CICs):* Strictly contraindicated in fully breastfeeding women before 6 months post-partum due to the estrogen component.

> **Clinical Relevance:** 
> Under the Government of India's **"Antara Programme"**, DMPA (150 mg IM) has been rolled out in the public health sector free of cost. Proper counseling of the beneficiary regarding the high likelihood of amenorrhea (lack of menses) is paramount. Reassure the patient that this is a safe, expected physiological effect of the drug and does not mean impure blood is accumulating in the body.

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
