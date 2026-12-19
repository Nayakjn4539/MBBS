---
status: pending
tags: []
subject: Obstetrics
topic: Complicated Pregnancy
up: 164
---

# Obesity in Pregnancy

### Definition and Classification
[[Obesity]] during pregnancy is a high-risk condition defined by a pre-pregnancy Body mass index (BMI) greater than or equal to 30 kg/m² or a body weight exceeding 90 kg. A normal BMI is considered to be between 20 and 24 kg/m². 

Obese women face significant challenges during the antenatal, intrapartum, and postpartum periods, requiring specialized multidisciplinary care.

### Optimal Weight Gain Recommendations
Due to existing fat deposition, the energy costs and maternal catabolism are significantly lower in obese women, altering the standard weight-gain protocols.

| Prepregnancy BMI Category | Recommended Weight Gain |
| :--- | :--- |
| **Normal** (19.8–26 kg/m²) | 11.5–16 kg (25–35 lbs) |
| **Overweight** (26–29 kg/m²) | 7–11.5 kg (15–25 lbs) |
| **Obese** (> 30 kg/m²) | 5–9 kg (11–20 lbs) |

*Note: For morbidly obese women who develop gestational diabetes mellitus, the dietary caloric intake is often restricted to 12 Kcal/kg.*

---

### Maternal Complications
The presence of maternal obesity directly influences the function of nearly every organ system and compounds the normal physiological changes of pregnancy.

#### Antenatal Complications
*   **Metabolic and Cardiovascular:** Profound increase in the incidence of gestational diabetes mellitus and [[Hypertensive Disorders in Pregnancy|hypertensive disorders of pregnancy]], particularly [[preeclampsia]].
*   **Exacerbation of Preexisting Disease:** Worsening of type 2 diabetes, [[chronic hypertension]], coronary heart disease, cardiomyopathy, and [[sleep apnea]].
*   **Physical Limitations:** Dyspnea on exertion and increased incidence of [[osteoarthritis]] complaints.
*   **Diagnostic Challenges:** Significant difficulty in diagnosing fetal presentation by palpation, auscultating fetal heart sounds, and reduced diagnostic accuracy of obstetrical ultrasound.

#### Intrapartum Complications
*   **Labor Abnormalities:** High rates of dysfunctional labor, prolonged labor, and abnormal uterine contractions. 
*   **Operative Delivery:** Markedly increased rates of [[cesarean section]] and a much higher incidence of failed [[vaginal birth after cesarean]] (VBAC).
*   **Anesthetic Challenges:** Extreme difficulty in the placement of epidural analgesia and spinal anesthesia. There is also a high risk of life-threatening complications from failed or difficult [[endotracheal intubation]] and impaired ventilation.

#### Postpartum Complications
*   **Thromboembolism:** High risk for [[deep vein thrombosis]] (DVT) and [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]] in the puerperium.
*   **Wound Complications:** High incidence of wound infection, wound breakdown, and fatal complications like [[necrotizing fasciitis]].
*   **Lactation and Mental Health:** Increased risk of lactation failure and postpartum depression.

---

### Fetal and Neonatal Complications
Maternal obesity creates a toxic metabolic environment that adversely impacts embryonic development and fetal growth. 

*   **Early Pregnancy Loss:** Increased incidence of first-trimester miscarriage.
*   **Congenital Defects:** Higher rates of [[congenital anomalies]], especially [[neural tube defects]] (NTDs).
*   **Growth Disorders:** Fetal macrosomia is highly prevalent, which directly increases the risk of [[shoulder dystocia]], severe birth injuries (e.g., brachial plexus palsy), and low Apgar scores.
*   **Mortality:** Increased incidence of stillbirth and overall perinatal mortality.
*   **Long-Term Sequelae:** Fetuses born to obese mothers have a higher predisposition to developing obesity and coronary heart disease in their adult life.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathophysiological cascade from Maternal Obesity to Insulin Resistance, leading to Gestational Diabetes, Fetal Hyperglycemia, Fetal Macrosomia, and ultimately Shoulder Dystocia.

---

### Clinical Management Principles

#### 1. Preconceptional Counseling
*   **Weight Optimization:** Preconceptional counseling emphasizing weight reduction and lifestyle modifications is mandatory.
*   **Folic Acid:** High-dose folic acid supplementation to reduce the risk of neural tube defects.
*   **Screening:** Evaluate for underlying [[metabolic syndrome]], hypertension, and diabetes before conception.

#### 2. Antenatal Care
*   **Monitoring:** Vigilant, continuous monitoring of blood pressure and blood sugar levels throughout the gestation.
*   **Nutrition:** Strict adherence to weight gain guidelines and specific caloric limits.

#### 3. Intrapartum and Postpartum Care
*   **Delivery Planning:** Ensure the presence of a senior anesthesiologist and pediatrician at the time of delivery. Anticipate shoulder dystocia and have maneuvers ready.
*   **Incision Selection:** In cases of massive abdominal panniculus during a cesarean section, customized surgical incisions may be required.
*   **Thromboprophylaxis:** Strict adherence to DVT prophylaxis using graduated compression stockings, early mobilization, hydration, and prophylactic low molecular weight heparin when indicated.

---

### Special Scenario: Pregnancy After Bariatric Surgery
With the rising obesity epidemic, many women conceive after undergoing bariatric surgery (e.g., Roux-en-Y gastric bypass or laparoscopic adjustable gastric banding). 
*   **Benefits:** These pregnancies generally show improved glucose control and significantly lower rates of gestational diabetes mellitus, hypertension, and macrosomia compared to pregnancies prior to weight loss.
*   **Risks:** Physicians must maintain special vigilance for signs of [[Intestinal Obstruction in neonate|intestinal obstruction]] and the potential need for gastric band adjustments during the pregnancy. 

---

### Memory Aid
To easily remember the major complications of maternal obesity, use the mnemonic **OBESE**:
*   **O** - Operative delivery increased (Cesarean sections, failed VBAC)
*   **B** - Blood pressure and Blood clots (Preeclampsia, DVT/PE)
*   **E** - Endocrine issues (GDM, Exacerbation of Type 2 DM)
*   **S** - Shoulder dystocia & Stillbirth (due to Macrosomia)
*   **E** - Embryonic anomalies (Neural tube defects, Miscarriage)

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
