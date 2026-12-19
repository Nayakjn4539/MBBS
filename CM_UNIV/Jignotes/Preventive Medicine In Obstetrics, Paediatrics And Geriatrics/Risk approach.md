---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 341
---

# Risk approach

### <u>**The Risk Approach in Maternal and Child Health (MCH)**</u>

**Concept and Definition**
* The *risk approach* is fundamentally a <u>managerial tool</u> designed for the better and more efficient use of scarce health resources. 
* **Core Philosophy:** *"Something for all, but more for those in need—in proportion to the need"*.
* It is based on the early detection of mothers and children with high-risk factors.
* **Goal:** All mothers and children receive essential routine care, while those at high risk receive *additional, specialized, and skilled care*, including early referral and hospitalization.

**Assessment of "Degrees of Risk"**
The degree of risk of a specific factor is calculated by scoring it based on four key components:
* **M**agnitude: Extent and severity of the problem.
* **T**reatability: Responsiveness to treatment and control.
* **C**ost-effect: In terms of alleviating human suffering.
* **C**ommunity attitude: Level of social concern.

> **Mnemonic:** **M**y **T**eacher **C**an't **C**ook! 
> (**M**agnitude, **T**reatability, **C**ost-effect, **C**ommunity attitude)

> [!warning] Diagram Alert
> Flowchart demonstrating the Risk Approach Triage System in MCH: Universal routine care for all patients vs. Specialized care, early referral, and hospitalization exclusively for At-Risk groups.

---

### <u>**1. High-Risk (At-Risk) Mothers**</u>
The central purpose of antenatal care is to identify these high-risk cases as early as possible and arrange skilled care for them. 

**Criteria for Identifying At-Risk Mothers:**
* **Age and Parity:** Elderly primigravida (≥ 30 years), elderly grandmultiparas (> 5 parity), or primipara < 16 years.
* **Anthropometry:** Short-statured primigravida (≤ 140 cm).
* **Obstetric Complications:** Malpresentations (e.g., breech, transverse lie), twins, hydramnios, antepartum hemorrhage, threatened abortion, pre-eclampsia, and eclampsia.
* **Bad Obstetric History (BOH):** Previous stillbirth, intrauterine death, manual removal of placenta, history of previous caesarean section or instrumental delivery, or three or more consecutive spontaneous abortions.
* **Associated Systemic Diseases:** Anemia, cardiovascular disease, kidney disease, diabetes, tuberculosis, liver disease, HIV, malaria, asthma, etc..
* **Prolonged Pregnancy:** > 14 days after the expected date of delivery (EDD).

> **Mnemonic:** **S**hort **E**lephants **A**lways **M**ake **P**oor **T**ea!
> **S**hort stature (≤140 cm)
> **E**lderly primi (>30 years) / Grandmultipara
> **A**nemia / Associated systemic diseases 
> **M**alpresentations
> **P**revious complications (abortions, CS, stillbirths)
> **T**wins / Toxemia (Pre-eclampsia/Eclampsia)

---

### <u>**2. High-Risk (At-Risk) Infants**</u>
Childhood morbidity and mortality can be vastly minimized if children at risk are identified early.

**Criteria for Identifying At-Risk Infants:**
* Birth weight less than 2.5 kg (Low Birth Weight).
* Twins or multiple births.
* Birth order 5 and more.
* Artificial feeding or absence of breastfeeding.
* Weight below 70% of the reference standard / expected weight (Grade II and III malnutrition).
* Failure to gain weight during three successive months.
* Children with severe acute infections (measles, whooping cough), PEM, or diarrhea.
* Working mother, single parent, or death of either/both parents.
* Spacing of children less than 2 years.

> **Mnemonic:** **L**ittle **T**wins **A**lways **F**ail **W**eight **M**onitoring
> **L**ow birth weight (<2.5 kg)
> **T**wins
> **A**rtificial feeding
> **F**ailure to gain weight
> **W**orking mother / Single parent
> **M**alnutrition (Weight <70% / PEM)

---

### <u>**Clinical Relevance: Triage and Referral Categories**</u>
Once risks are identified, targeted referral must be executed efficiently to minimize maternal and infant mortality. 

| **Category** | **Action / Destination** | **Indications / Risk Factors** |
| :--- | :--- | :--- |
| **Category 1** | Referral to Health Center Doctor (PHC) | Active TB, severe anemia (Hb ≤ 50%), productive cough > 3 weeks, pain during urination, previous convulsions outside pregnancy. |
| **Category 2** | Referral to Obstetrician | Age > 35, parity > 5, twins, hydramnios, malpresentations, current hypertension or convulsions, recent stillbirth/neonatal death. |
| **Category 3** | Referral for Hospital Delivery | Primipara height < 150 cm or age < 16 years, previous forceps/vacuum delivery, previous PPH or manual removal of placenta (≥ 3 times). |

---

### <u>**Controversies & Limitations of the Risk Approach**</u>
* **Loss of Focus:** If strictly applying criteria like anemia, short stature, and bad obstetric history, *over 90% of pregnant women in developing countries like India would be classified as "at-risk"*. This heavily dilutes the focus of the intervention.
* **Neglecting "Low-Risk" Women:** Research shows that *about 50% of maternal deaths occur in women with absolutely no identifiable risk factors*. This means that the probability of a pregnant woman with any risk factor dying due to pregnancy-related causes is just as much as in a woman without any risk factor.
* **Over-reliance on TBAs:** Attempting to refer all "at-risk" cases to hospitals can convey to health workers that they cannot render care, paradoxically leading to an increased reliance on traditional birth attendants (dais) when hospital access is complicated.
* **Bottom Line:** While the risk approach is highly useful for triage and strategic resource allocation, it underlines the need to provide *essential antenatal care for all* women.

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
