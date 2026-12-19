---
status: pending
tags: []
subject: Obstetrics
topic: Safe Motherhood, Epidemiology And Obstetrics In Developing Countries
up: 284
---

# Perinatal Mortality Rate and Causes

### Definition and Parameters of Perinatal Mortality

[[Perinatal mortality]] is a critical indicator that closely reflects the standards of medical care and the effectiveness of social and public health measures within a country. 

*   **Standard Definition:** It is defined as deaths among fetuses weighing 1000 g or more at birth (corresponding to 28 weeks of gestation) who die before or during delivery, or within the first 7 days of delivery.
*   **WHO Limit of Viability:** The [[World Health Organization#World Health Organization|World Health Organization]] defines the limit of viability as a [[Human Chorionic Gonadotropin|fetus]] weighing 500 g (gestational age 22 weeks) or having a body length of 25 cm crown-heel or more.
*   **International Comparisons:** For comparing data across nations, only the deaths of fetuses or infants weighing > 1000 g at birth should be included. This is because many early fetal deaths are under-reported in developing countries. 

**Formula for Perinatal Mortality Rate (PMR)**
The perinatal mortality rate is expressed as the number of such deaths per 1000 total births. According to the WHO definition, which is more appropriate in nations with well-established vital records, the PMR is calculated as:

$\frac{\text{Late fetal deaths (28 weeks gestation and more)} + \text{early neonatal deaths (first week) in one year}}{\text{Live births} + \text{late fetal deaths (28 weeks gestation and more) in the same year}} \times 1000$.

> [!warning] Diagram Alert
> flowchart showing the classification of perinatal mortality including late fetal deaths and early neonatal deaths

### Causes of Perinatal Mortality

In developing countries, the high rates of maternal deaths and perinatal deaths are heavily driven by factors such as unregulated fertility, unsafe abortion, inadequate [[antenatal care]], and a lack of trained birth attendants. The specific medical causes of perinatal mortality are broadly categorized into four main domains. 

| Cause of Perinatal Mortality                    | Incidence Percentage |
| :---------------------------------------------- | :------------------- |
| **Infection**                                   | 33%                  |
| **Birth asphyxia and trauma**                   | 28%                  |
| **Preterm birth and/or Low Birth Weight (LBW)** | 24%                  |
| **Congenital malformation**                     | 15%                  |
*Data derived from epidemiological studies of perinatal mortality.*

*Mnemonic to remember the major causes of Perinatal Mortality:* 
**I B P C** $\rightarrow$ **I**nfants **B**ear **P**erinatal **C**omplications
*   **I**nfection
*   **B**irth asphyxia & trauma
*   **P**reterm birth / LBW
*   **C**ongenital malformations

#### Sub-components of Perinatal Mortality

**1. Stillbirths (Late Fetal Deaths)**
Stillbirths represent the fetuses that die before or during the intrapartum period. The primary causes include:
*   **Birth asphyxia and trauma:** Accounts for 30% of stillbirths.
*   **Pregnancy complications:** Accounts for another 30% of stillbirths.
*   **Congenital malformations and other causes:** Account for the remaining 15%.

**2. Early Neonatal Deaths**
Neonatal death is the death of an infant within 28 days after birth, but *early* [[Still births and Neonatal deaths#Neonatal Deaths|neonatal deaths]] occur within the first 7 days, often within the first 48 hours. 
*   The causes of death within the first 7 days are almost entirely obstetrically related.
*   About two-thirds of all neonatal deaths are directly related to prematurity.

### Proven Interventions to Reduce Perinatal Mortality

Approximately 80% of these deaths are preventable through actions that are effective and affordable in developing country settings. The interventions must be targeted across the continuum of obstetric care and neonatal care.

**Intrapartum and Immediate Postpartum Interventions**
*   **Skilled attendant:** Ensuring a trained professional is present at birth significantly reduces birth asphyxia and maternal trauma.
*   **Management of Complications:** Effective management of obstetric complications (such as [[obstructed labor]] and maternal hemorrhage) directly correlates with infant survival.
*   **Basic newborn care:** Includes immediate resuscitation at birth, maintenance of warmth to prevent hypothermia, and strict infection control.
*   **Breastfeeding:** Early and exclusive breastfeeding provides essential immunological protection and nutrition.
*   **Referral system:** Prompt referral of the sick neonate to a special care unit or neonatal intensive care unit.

**Antenatal and Public Health Interventions**
*   **Screening and Counseling:** Implementing [[Anencephaly#Prenatal Diagnosis|prenatal diagnosis]] and genetic counseling to identify and manage congenital malformations.
*   **Community Education:** Educating the community to utilize family planning services to prevent unwanted pregnancies, and maximizing the use of available maternity care and child health care services.
*   **Quality Improvement:** Conducting continuous autopsy studies of all perinatal deaths and maintaining regular demographic studies and clinical interdepartmental meetings to analyze and solve perinatal mortality problems.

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
