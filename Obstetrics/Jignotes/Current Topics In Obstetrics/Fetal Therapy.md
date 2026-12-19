---
status: pending
tags: []
subject: Obstetrics
topic: Current Topics In Obstetrics
up: 296
---

# Fetal Therapy

**Fetal Therapy** encompasses a range of medical and surgical interventions aimed at treating fetal conditions in utero to prevent fetal demise, irreversible organ damage, or severe neonatal morbidity. Advancements in [[Anencephaly#Prenatal Diagnosis|prenatal diagnosis]], fetal echocardiography, and [[ultrasonography]] have made the fetus an independent patient amenable to direct treatment.

---

### Medical Fetal Therapy

Medical therapies involve administering medications to the mother, which cross the placenta to reach the fetal circulation and treat specific fetal conditions.

| Fetal Condition | Maternal Intervention/Medication | Clinical Goal |
| :--- | :--- | :--- |
| **[[Congenital Adrenal Hyperplasia]] (CAH)** | [[Dexamethasone]] | Specifically for [[Congenital Adrenal Hyperplasia#21-Hydroxylase Deficiency\|21-hydroxylase deficiency]]. Given prenatally to the mother to reduce or prevent fetal genital virilization (though this remains controversial). |
| **Fetal Thyrotoxicosis** | Thionamide drugs | Treats fetal hyperthyroidism and prevents nonimmune hydrops, fetal demise, or goiter caused by transplacental passage of maternal thyroid-stimulating immunoglobulins (e.g., in [[Graves Disease\|Graves disease]]). |
| **Fetal Anemia / Rh Alloimmunization** | Intrauterine Fetal Transfusion | Transfusion of packed red blood cells (via intravascular transfusion or intraperitoneal transfusion) to correct severe anemia, improve oxygenation, and resolve hydrops fetalis. |
| **Fetal Arrhythmias** | Antiarrhythmic agents (e.g., [[Digoxin]]) | Administered to the mother to treat fetal supraventricular tachycardia or [[atrial flutter]] and prevent secondary fetal heart failure. |

---

### Surgical Fetal Therapy

Surgical interventions are considered when the fetus faces a lethal condition or severe, irreversible morbidity that cannot wait until postnatal life. These procedures require a highly-skilled multidisciplinary team.

#### 1. Open Fetal Surgery
This involves a maternal [[Septic Abortion#Laparotomy|laparotomy]] and hysterotomy to directly expose and operate on the fetus.

*   **Preoperative Care:** Extensive counseling regarding risks, including preterm labor and the requirement for Cesarean delivery in current and all future pregnancies.
*   **Anesthesia:** General endotracheal anesthesia is mandatory to suppress uterine contractions and fetal responses.
*   **Procedure:**
    *   Guided by ultrasound to avoid the placental edge, a hysterotomy is made using a stapling device to ensure hemostasis.
    *   Warmed fluid is continuously infused via a rapid infusion device to replace lost amnionic fluid.
    *   The fetus is gently manipulated for continuous pulse oximetry monitoring and venous access.
*   **Postoperative Care (Tocolysis):** 
    *   Intravenous [[Magnesium sulfate]] for 24 hours.
    *   Oral [[Indomethacin]] for 48 hours.
    *   Oral Nifedipine continued until delivery.
    *   Prophylactic antibiotics are administered for 24 hours.
*   **Key Indication:** 
    *   **[[Neural Tube defects|Spina Bifida]] / Myelomeningocele:** The first nonlethal birth defect treated with fetal surgery. The Management of Myelomeningocele Study (MOMS) trial demonstrated that prenatal repair leads to the reversal of the Arnold-Chiari II malformation and significantly reduces the postnatal need for a ventriculoperitoneal shunt.

#### 2. Ex-Utero Intrapartum Treatment (EXIT Procedure)
The EXIT procedure is a specialized delivery technique designed to secure a fetal airway or perform critical surgical interventions while the fetus remains attached to the placenta, utilizing uteroplacental circulation for oxygenation.

*   **Indications:**
    *   Giant fetal neck masses (e.g., cervical teratoma, venolymphatic malformation).
    *   Congenital high airway obstruction sequence (CHAOS).
    *   Severe fetal [[micrognathia]].
    *   Removal of an endotracheal balloon following fetal surgery for congenital diaphragmatic hernia.
*   **Team Composition:** Obstetrician, maternal-fetal medicine specialist, pediatric surgeon, pediatric otolaryngologist, pediatric cardiologist, anesthesiologists, and neonatologists.
*   **Maternal and Fetal Risks:**
    *   Prolonged operating time (adds ~40 minutes).
    *   Increased risk of massive hemorrhage secondary to placental abruption or uterine atony.
    *   Increased incidence of wound complications.
    *   Higher risk for future [[uterine rupture]] or scar dehiscence.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise approach and decision-making process for determining fetal candidacy for Open Fetal Surgery versus EXIT Procedure based on specific congenital anomalies

#### 3. Minimally Invasive Fetal Surgery / Fetoscopy
Utilizes endoscopic instruments introduced percutaneously into the amniotic cavity under ultrasound guidance.

*   **Twin-Twin Transfusion Syndrome (TTTS):** 
    *   **Laser photocoagulation:** The treatment of choice for severe TTTS. Involves endoscopic laser ablation of the anastomotic vessels on the chorionic plate to halt the fetofetal blood transfer.
    *   **Septostomy:** Creating a hole in the dividing amniotic membrane to equalize fluid volumes.
*   **Selective Termination / Feticide:** 
    *   Performed in complicated multifetal pregnancies (e.g., anomalous fetus or severe TTTS threatening the co-twin).
    *   Techniques include bipolar umbilical cord coagulation, radiofrequency ablation, and microwave ablation of the umbilical cord. These are primarily used in monochorionic twin pregnancies to avoid transferring necrotic/thromboplastic material to the surviving fetus.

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
