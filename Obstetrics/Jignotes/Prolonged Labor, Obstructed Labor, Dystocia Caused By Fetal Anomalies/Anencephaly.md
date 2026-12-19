---
status: pending
tags: []
subject: Obstetrics
topic: Prolonged Labor, Obstructed Labor, Dystocia Caused By Fetal Anomalies
up: 196
---

# Anencephaly

### Overview of Anencephaly

Anencephaly is a lethal congenital anomaly and one of the most common types of [[Neural Tube Defects]] (NTDs). It is characterized by the absence of the calvarium (cranial vault) and the telencephalon (forebrain). It occurs due to the failure of the rostral neuropore to close during early embryogenesis. In the context of labor, it can be a significant maternal hazard, potentially causing [[prolonged labor]], [[obstructed labor]], and dystocia.

### Etiology and Risk Factors

The exact cause of Anencephaly is multifactorial, involving a combination of genetic and environmental factors. 

*   **Genetic Factors:** There is an increased incidence in female fetuses. The recurrence risk after having one affected child is approximately 4%.
*   **Maternal Medical Illness:** Overt diabetes mellitus (pregestational diabetes) strongly increases the risk of major birth defects, particularly Neural tube defects and cardiac anomalies.
*   **Socioeconomic Status:** More frequently observed in populations with lower socioeconomic status, often linked to nutritional deficiencies.
*   **Nutritional Deficiencies:** A lack of maternal [[Folic Acid|folic acid]] prior to conception and during early pregnancy is a major preventable risk factor.

> [!warning] Diagram Alert
> Ultrasound and clinical appearance of anencephalic fetus showing absence of cranial vault

### Prenatal Diagnosis

Early and accurate diagnosis is essential for proper obstetric management and parental counseling. 

#### Biochemical Screening
*   **Maternal serum alpha-fetoprotein (MSAFP):** This is the best screening test for Neural tube defects. It is typically evaluated between 14 to 22 weeks of gestation, with the optimal diagnostic window at 16 weeks. Elevated levels suggest an open neural tube defect.
*   **Acetylcholinesterase:** Measured in the [[amniotic fluid]] via amniocentesis, this enzyme is the most sensitive and specific biochemical marker for open neural tube defects like Anencephaly.

#### Imaging
*   **[[Ultrasonography]]:** The best and most definitive investigation for Anencephaly. 
    *   *Earliest detection:* Can be diagnosed as early as 10 weeks of gestation.
    *   *Optimal detection:* Best visualized at $\ge$ 14 weeks.
    *   *Key Sonographic Sign:* Complete absence of the calvarium above the orbits.

| Diagnostic Modality | Key Finding | Optimal Timing |
| :--- | :--- | :--- |
| **Ultrasonography** | Absence of fetal cranial vault | $\ge$ 14 weeks |
| **Maternal serum alpha-fetoprotein** | Elevated levels (> 2.5 MoM) | 15 - 18 weeks (Best at 16 wks) |
| **Amniotic Fluid Analysis** | Elevated Acetylcholinesterase | Second trimester |

### Associated Obstetric Complications

Anencephaly drastically alters the normal dynamics of pregnancy and parturition. 

#### 1. Polyhydramnios
Anencephaly is a classic fetal cause of severe [[Polyhydramnios]]. 
*   *Mechanism:* The fetus lacks normal swallowing reflexes due to central nervous system absence, leading to decreased absorption of amniotic fluid. Additionally, transudation of fluid from the exposed meninges contributes to the excess fluid volume. 
*   *Consequences:* This can lead to maternal respiratory distress, overdistension of the uterus, [[preterm labor]], and [[premature rupture of membranes]].

#### 2. Preterm Labor
Due to uterine overdistension from Polyhydramnios and potentially abnormal fetal endocrine signaling (such as absent or hypoplastic fetal adrenal glands), Anencephaly is commonly associated with preterm labor and prematurity.

### Labor Complications: Malpresentation and Dystocia

When a pregnancy with an anencephalic fetus reaches the third trimester or goes into labor, several mechanical issues can arise.

*   **Malpresentation:** Because the normal smooth, rounded vertex is absent, the fetal head does not adapt well to the lower uterine segment. This commonly results in a [[Face presentation]].
*   **Prolonged labor:** The irregular and soft presenting part (the facial bones or skull base) fails to exert uniform pressure on the cervix. This leads to poor cervical effacement and dilation, resulting in incoordinate uterine action and a prolonged first stage of labor.
*   **[[Shoulder dystocia]]:** The fetal shoulders in an anencephalic infant are often broad and disproportionately large compared to the small, malformed head. The head may deliver easily, but the wide shoulders can become impacted behind the maternal symphysis pubis, leading to severe shoulder dystocia.
*   **Obstructed labor:** If the malpresentation is unfavorable (e.g., mentoposterior face presentation) or if shoulder impaction occurs, it can lead to frank obstructed labor, putting the mother at risk for [[uterine rupture]], [[postpartum hemorrhage]], and maternal exhaustion.

### Obstetric Management

#### Antenatal Management
Once diagnosed prenatally, parents are extensively counseled regarding the lethal nature of the anomaly. [[Medical Termination of Pregnancy (MTP)]] is universally offered irrespective of the gestational age.

#### Intrapartum Management
If the patient presents in labor:
*   Continuous monitoring of maternal vitals and progress of labor is required using a [[Partograph]].
*   **Vaginal Delivery:** Usually anticipated, but the obstetrician must be prepared for dystocia. 
*   **Destructive Operations:** Because the fetus is non-viable, destructive obstetric operations are ethically and clinically acceptable to save the mother from the morbidity of a [[Cesarean section]]. If severe shoulder dystocia occurs, a [[Cleidotomy]] (surgical division of the fetal clavicles using embryotomy scissors) is indicated to collapse the shoulder girdle and facilitate vaginal extraction.

### Prevention

*   **Preconceptional Counseling:** Women with a previous history of an NTD-affected pregnancy require high-dose folic acid supplementation.
*   **Dosage:** 4 mg of folic acid daily, starting at least one month before conception and continuing through the first trimester, reduces the recurrence risk significantly. For women with no prior history, a routine dose of 400 mcg (0.4 mg) daily is recommended.

**Mnemonic for Elevated MSAFP:**
Think of **NTD**:
*   **N** - Neural tube defects (Anencephaly, Spina Bifida)
*   **T** - Twins / Teratoma / Turner syndrome (cystic hygroma)
*   **D** - Dates wrong (underestimation of gestational age) / Death of fetus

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
