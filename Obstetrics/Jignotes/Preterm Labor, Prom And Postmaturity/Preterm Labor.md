---
status: pending
tags: []
subject: Obstetrics
topic: Preterm Labor, Prom And Postmaturity
up: 152
---

# Preterm Labor

#### **Definition**
- Defined as labor that starts before the 37th completed week (< 259 days) of gestation, counting from the first day of the last menstrual period.
- Specifically characterized by regular uterine contractions associated with progressive cervical change (effacement and dilatation) before 37 weeks. 

#### **Pathophysiology and Risk Factors**
- **Obstetric and Fetal Factors:** Multifetal pregnancy, [[Abnormalities of Placenta#Placental Infarction|placental infarction]], premature cervical dilatation, cervical insufficiency, hydramnios, uterine fundal abnormalities, and fetal anomalies.
- **Maternal Medical Illnesses:** Severe maternal illness due to infections, [[autoimmune diseases]], and [[gestational hypertension]].
- **Role of Infection:** Antenatal reproductive tract infection can evoke the production of inflammatory [[Cytokines|cytokines]] (such as tumor necrosis factor and [[interleukins]]-1, -6, and -8). These cytokines directly stimulate prostaglandin production, initiating preterm labor.

#### **Predictors of Preterm Labor**
- **Clinical predictors:**
  - Multiple pregnancy
  - History of preterm birth
  - Presence of genital tract infection
  - Symptoms of preterm labor (e.g., pelvic pressure, backache, vaginal discharge, or bleeding).
- **Biophysical predictors:**
  - Uterine contractions > 4/hr.
  - [[Surgical Methods of Induction of Labour|Bishop score]] > 4.
  - Cervical length (measured by transvaginal ultrasound or TVS) < 25 mm.
- **Biochemical predictors:**
  - Detection of fetal fibronectin (fFN) in the cervicovaginal discharge.
  - Elevated levels of interleukins (IL-6, IL-8) and tumor necrosis factor-alpha (TNF-a).

#### **Diagnosis**
- Early differentiation between true and false labor is challenging. Uterine activity alone can be misleading due to [[Differential Diagnosis of Pregnancy|Braxton Hicks contractions]] (irregular, nonrhythmical contractions that can be painful or painless).
- The diagnosis is confirmed by:
  1. Regular uterine contractions with or without pain (at least one in every 10 minutes).
  2. Cervical dilatation (> 2 cm) and cervical effacement (80%).
  3. Cervical length < 2.5 cm and funneling of the internal os (measured by TVS).
  4. Symptoms like pelvic pressure, backache, and vaginal discharge or bleeding. 
- *Note: Clinically, it is better to overdiagnose preterm labor than to ignore the possibility of its presence*.

#### **Management of Preterm Labor**
The management approach focuses on preventing premature delivery if possible, arresting labor temporarily to allow for fetal lung maturity, and preparing for a safe delivery. 

To easily remember the management principles, use the mnemonic **TACTICS**:
- **T**ransfer antenatally to a tertiary center equipped with a Neonatal Intensive Care Unit (NICU).
- **A**ntibiotics administered to prevent neonatal infection with Group B Streptococcus (GBS). *Note: Antimicrobial treatment for the sole purpose of preventing delivery in women with preterm labor and intact membranes is not recommended, as fetal exposure in this setting has been associated with an increased risk of [[cerebral palsy]] at age 7 years*.
- **C**orticosteroids (such as betamethasone or [[dexamethasone]]) administered to the mother to reduce the risks of [[neonatal respiratory distress syndrome]] (RDS), intraventricular hemorrhage (IVH), and [[necrotizing enterocolitis]] (NEC).
- **T**ocolytics (tocolytic drugs) given to the mother for a short period to temporarily arrest labor unless contraindicated.
- **I**ntrapartum monitoring utilizing careful continuous electronic fetal monitoring.
- **C**areful, slow vaginal delivery to avoid rapid compression and decompression of the fetal head. Delivery may be assisted by an [[episiotomy]] to minimize head compression if there is perineal resistance. An epidural analgesia is the method of choice for pain relief.
- **S**pecialist presence, specifically a neonatologist or pediatrician, must be available at the time of delivery for immediate newborn resuscitation and care.

> [!warning] Diagram Alert
> Flowchart illustrating the management steps for preterm labor, from diagnosis and initial assessment (cervical length, fetal fibronectin) to the administration of corticosteroids, tocolytics, and decisions regarding delivery based on gestational age and fetal well-being

#### **Complications of Preterm Birth**
Prematurity is a major contributor to neonatal mortality and morbidity, and the leading cause of death among children younger than 5 years of age. Compared to term infants, preterm infants have a significantly higher risk of:
- Cerebral palsy
- Sensory deficits
- Learning disabilities
- Respiratory illnesses (such as neonatal RDS)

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
