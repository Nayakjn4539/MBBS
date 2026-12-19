---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 303
---

# What are the indicators of maternal and child

### **Indicators of Maternal and Child Health (MCH) Care**

Maternal and child health status is assessed through the measurement of mortality, morbidity, growth, and development. The commonly used mortality indicators to assess MCH care are broadly classified into maternal and childhood indicators.

**Table 1: Key Indicators of MCH Care**
| Category | Specific Indicators |
| :--- | :--- |
| **Maternal Indicators** | • Maternal Mortality Ratio (MMR) |
| **Infancy & Childhood Indicators** | • Perinatal mortality rate (PMR)<br>• Neonatal mortality rate (NMR)<br>• Post-neonatal mortality rate<br>• Infant mortality rate (IMR)<br>• 1-4 year mortality rate (Child death rate)<br>• Under-5 mortality rate (Child mortality rate)<br>• Child survival rate |

---

### **Perinatal Mortality Rate (PMR)**

**Definition:** Perinatal mortality includes both late fetal deaths (stillbirths at 28 weeks gestation and more) and early neonatal deaths (within the first week of life). 
The PMR is calculated as: 
*(Late fetal deaths + early neonatal deaths in a given year) / (Total live births in the same year) × 1000*.

> [!warning] Diagram Alert
> Flowchart illustrating mortality in and around infancy, marking the specific timeframes for stillbirths, perinatal, early neonatal, late neonatal, and post-neonatal periods along a timeline starting from 28 weeks of gestation up to 1 year of life

#### **Causes of Perinatal Mortality**
The causes of perinatal mortality are multifaceted and often involve complications in the mother, the placenta, or the fetus. They are classified into four main chronological groups:

**1. Antenatal Causes**
*   *Maternal Diseases:* Hypertension, cardiovascular diseases, diabetes, tuberculosis, and anemia.
*   *Pelvic Diseases:* Uterine myomas, endometriosis, ovarian tumors.
*   *Anatomical Defects:* Uterine anomalies, incompetent cervix.
*   *Other Maternal Factors:* Endocrine imbalance, blood incompatibilities, malnutrition, toxemias of pregnancy, antepartum hemorrhages, and advanced maternal age.
*   *Fetal Factors:* Congenital defects.

**2. Intranatal Causes**
*   Birth injuries.
*   Asphyxia.
*   Prolonged effort time (prolonged labor).
*   Obstetric complications.

**3. Postnatal Causes**
*   Prematurity.
*   Respiratory distress syndrome (RDS).
*   Respiratory and alimentary infections.
*   Congenital anomalies.

**4. Unknown Causes**
*   In some cases, the exact cause of perinatal death is not clinically ascertainable.

> **💡 Mnemonic to remember the Causes of Perinatal Mortality!**
> 
> **For Intranatal Causes:** Remember **"BAPO"** 
> *   **B**irth injuries
> *   **A**sphyxia
> *   **P**rolonged effort time
> *   **O**bstetric complications
> 
> **For Postnatal Causes:** Remember **"CRIP"** 
> *   **C**ongenital anomalies
> *   **R**espiratory distress syndrome
> *   **I**nfections (Respiratory & Alimentary)
> *   **P**rematurity

---

#### **Prevention of Perinatal Mortality**
Measures to reduce perinatal mortality require a comprehensive approach focusing on maternal health, safe delivery, and immediate newborn care. Key interventions include:

*   **Pre-conceptional & Antenatal Interventions:**
    *   *Medical Advice:* Advising women with pre-existing medical problems to avoid pregnancy until their health improves.
    *   *Birth Spacing:* Encouraging adequate intervals between pregnancies.
    *   *Prophylaxis:* Administering tetanus toxoid immunization and Iron-Folic Acid (IFA) tablets to control maternal anemia.
    *   *Early Management:* Prompt diagnosis and early treatment of maternal complications during pregnancy.
*   **Intranatal Interventions:**
    *   *Institutional Delivery:* Ensuring women identified as "high risk" deliver in well-equipped healthcare institutions.
    *   *Emergency Obstetric Care:* Immediate referral and appropriate care for emergency obstetric complications.
    *   *Clean Practices:* Adhering to safe and clean delivery practices (the "5 Cleans": clean hands, clean surface, clean blade, clean cord tie, and clean cord stump).
*   **Postnatal Interventions:**
    *   *Essential Newborn Care:* Proper thermal management, infection prevention, and early initiation of breastfeeding.
    *   *Neonatal Resuscitation:* Prompt resuscitation of newborns who fail to establish a spontaneous cry at birth.

**🩺 Clinical Relevance:**
*Perinatal mortality is an excellent proxy for evaluating the overall quality of obstetric and pediatric care provided around the time of birth. Since stillbirths and early neonatal deaths share similar underlying etiologies (such as asphyxia, low birth weight, and maternal health status), a high PMR in a community directly signals the need for urgent strengthening of essential and emergency obstetric care (EmOC) and newborn resuscitation facilities.*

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
