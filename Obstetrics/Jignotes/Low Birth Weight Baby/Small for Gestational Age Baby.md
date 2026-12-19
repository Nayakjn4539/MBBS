---
status: pending
tags: []
subject: Obstetrics
topic: Low Birth Weight Baby
up: 228
---

# Small for Gestational Age Baby

### Small for Gestational Age (SGA) 

#### Definition
A Small for Gestational Age (SGA) baby is defined as an infant whose birth weight is less than the 10th percentile for the corresponding gestational age. The absolute birth weight is typically less than 2.5 kg at term. 

It is important to differentiate SGA from Intrauterine Growth Restriction (IUGR) or [[Fetal Growth Restriction]] (FGR). The term SGA is primarily a neonatal description of size, whereas IUGR/FGR refers to a fetus that has failed to reach its predetermined genetic growth potential due to a pathological process. 

#### Classification of SGA
SGA infants are broadly divided into two major categories:

1. **Constitutionally Small SGA (Normal):** These infants are small due to normal biological and genetic factors (such as maternal ethnicity, female gender, or low maternal body mass index). They have reached their full genetic growth potential and generally have a normal perinatal outcome.
2. **Pathologically Small SGA (IUGR):** These infants are small due to an underlying pathological process (intrinsic or extrinsic) that prevented them from achieving their expected growth. They are at high risk for perinatal morbidity and mortality.

> [!warning] Diagram Alert
> flowchart demonstrating the classification of an sga baby into constitutionally small versus pathologically small iugr categories with respective clinical outcomes

#### Pathophysiology of Pathological SGA (IUGR)
The underlying pathology in SGA with growth restriction usually relates to a deficit in the delivery or utilization of substrates:
* **Reduced Nutrients:** Due to maternal malnutrition or severe systemic disease.
* **Placental Insufficiency:** Reduced transfer of oxygen and nutrients across the placenta to the fetus.
* **Reduced Utilization:** Fetal intrinsic factors (e.g., chromosomal anomalies, congenital infections) impairing cellular metabolism.

**Cellular Changes:**
* **Symmetric SGA (Early insult):** Results in a generalized reduction in total **cell numbers**. The brain, body, and organs are proportionately reduced in size. 
* **Asymmetric SGA (Late insult):** Results in a reduction in **cell size** rather than cell number. Brain sparing occurs, meaning the fetal head circumference remains relatively normal, while the abdominal circumference is markedly reduced due to the depletion of liver glycogen stores and diminished subcutaneous fat.

**Amniotic Fluid Changes:**
Because of chronic hypoxia, the fetus redistributes blood flow to vital organs (brain, heart, adrenals) at the expense of less vital organs (kidneys, lungs). Decreased renal blood flow leads to decreased fetal urine output, and decreased pulmonary blood flow lowers the pulmonary contribution to amniotic fluid. This ultimately causes [[oligohydramnios]].

#### SGA vs. Pathological Growth Restriction (IUGR)

| Characteristics | Constitutionally Small SGA (Normal) | Pathologically Small SGA (IUGR) |
| :--- | :--- | :--- |
| **Birthweight** | < 10th percentile (usually < 2.5 kg) | < 10th percentile (can also be < 25th percentile in severe early-onset cases) |
| **Etiology** | Normal biological/genetic factors | Intrinsic or extrinsic pathological process |
| **Ponderal Index** | Normal | Low |
| **Subcutaneous Fat** | Normal | Reduced |
| **Neonatal Course**| Usually uneventful | Complicated (e.g., hypoglycemia, birth asphyxia) |
| **RBC Count** | Normal | Elevated number of nucleated red blood cells |

#### Clinical Features & Neonatal Morbidities
An infant born with pathological SGA frequently presents with a characteristic appearance: 
* The baby looks thin, wasted, and old.
* The skin is loose, dry, and wrinkled due to an absolute lack of subcutaneous fat. 
* The face may bear an anxious, hyper-alert expression. 
* There is often a noticeable reduction in muscle mass.
* The umbilical cord and skin may be stained with meconium.

**Complications associated with Pathological SGA**
*Mnemonic to remember the major morbidities:* **H**appy **N**eonates **H**ave **P**erfect **H**ealth 
* **H**ypoglycemia: Due to inadequate liver glycogen reserves and reduced gluconeogenesis.
* **N**ecrotizing Enterocolitis: Caused by bowel ischemia resulting from the redistribution of blood flow.
* **H**ypocalcemia: Due to impaired placental transport of calcium in utero.
* **P**olycythemia (Hyperviscosity): Fetal response to chronic intrauterine hypoxia leads to increased erythropoiesis and an elevated hematocrit. 
* **H**yperbilirubinemia: Due to the breakdown of the increased red blood cell mass (polycythemia).
* **Birth Asphyxia & Meconium Aspiration:** Intrauterine hypoxia increases the risk of vagal stimulation, resulting in meconium passage and subsequent [[Meconium Aspiration Syndrome]] (MAS). 
* **Hypothermia:** Due to the lack of insulating subcutaneous fat and a high surface-area-to-body-weight ratio.

#### Management 
The management of a Small for Gestational Age baby requires anticipation, monitoring, and immediate postnatal resuscitation.

**Intrapartum Management**
* Ensure the delivery takes place in an equipped institution with intensive intrapartum monitoring capabilities.
* Close monitoring for fetal distress (via continuous electronic fetal monitoring), as the SGA fetus has poor reserves to tolerate the stress of uterine contractions.
* Avoid rapid compression and decompression of the fetal head during vaginal delivery.
* Prompt delivery via [[cesarean section]] if fetal distress appears or if there is severe oligohydramnios with cord compression. 

**Neonatal Management**
* A skilled pediatrician or neonatologist must be present at the time of birth.
* **Resuscitation:** Immediate clearing of the airway is critical, especially if meconium is present. 
* **Thermal Regulation:** The baby should immediately be placed in a warm incubator or under a radiant warmer to prevent [[hypothermia]]. 
* **Hypoglycemia Prevention:** Capillary blood glucose levels must be checked within 30 minutes to 2 hours of delivery. Early and frequent feeding is recommended. If blood sugar falls < 40 mg/dL, intravenous 10% [[Glucose|Dextrose]] infusion (60-80 mL/kg/day) is initiated.
* **Intensive Care:** Admission to the Neonatal Intensive Care Unit (NICU) is highly recommended for continuous monitoring of vital signs, calcium levels, and hematocrit.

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
