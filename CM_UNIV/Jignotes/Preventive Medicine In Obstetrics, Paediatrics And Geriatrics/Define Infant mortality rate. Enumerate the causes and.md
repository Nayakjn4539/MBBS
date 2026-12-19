---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 284
---

# Define Infant mortality rate. Enumerate the causes and

### **Definition of Infant Mortality Rate (IMR)**

**Infant Mortality Rate (IMR)** is defined as the ratio of infant deaths registered in a given year to the total number of live births registered in the same year, usually expressed as a rate per 1,000 live births.

**Formula:**
`IMR = (Number of deaths of children < 1 year of age in a year / Total number of live births in the same year) × 1000`.

---

### **Causes of Infant Mortality**

The medical causes of infant mortality are classically divided into two distinct age periods: the neonatal period (0-4 weeks) and the post-neonatal period (1-12 months).

| **Neonatal Mortality (0-4 weeks)** | **Post-neonatal Mortality (1-12 months)** |
| :--- | :--- |
| Low birth weight and prematurity | Diarrhoeal diseases |
| Birth injury and difficult labour | Acute respiratory infections (ARI) |
| Sepsis | Other communicable diseases |
| Congenital anomalies | Malnutrition |
| Haemolytic diseases of the newborn | Congenital anomalies |
| Conditions of placenta and umbilical cord | Accidents |
| Tetanus | |
*Note: Low birth weight and prematurity are the most common causes of infant mortality in India*.

#### **Factors Affecting Infant Mortality**
Infant mortality is a complex issue driven by the interaction of multiple determinants. 
1. **Biological Factors:** 
   * **Birth Weight:** Babies weighing < 2.5 kg or > 4 kg are at a special risk of mortality. 
   * **Age of the Mother:** IMR is significantly greater when the mother is very young (< 19 years) or relatively older (> 30 years).
   * **Birth Order & Spacing:** IMR escalates rapidly from the third birth order onwards, and closely spaced pregnancies (less than 2 years apart) severely compromise both maternal and infant health.
   * **Multiple Births & Family Size:** Multiple pregnancies and larger family sizes correlate with a higher incidence of malnutrition and infectious episodes.
2. **Economic Factors:** 
   * Poverty, low socio-economic status, and residing in slum areas are directly proportional to high IMR.
3. **Socio-Cultural Factors:** 
   * **Breastfeeding:** Early weaning and bottle-feeding in unhygienic conditions drastically increase mortality compared to exclusive breastfeeding.
   * **Maternal Illiteracy & Early Marriage:** Teenage pregnancies and lack of maternal education are huge barriers to healthy child-rearing.
   * **Gender Bias:** In many regions, female infants experience higher mortality due to neglect in nutrition and healthcare.
   * **Environmental Sanitation:** Lack of safe water, poor housing, and untrained *dais* (traditional birth attendants) observing brutal customs (like applying cow dung to the cord) increase infection risks.

> **Mnemonic for Factors Affecting IMR: "BABY CRIES"**
> * **B** - *Birth* weight & *Birth* spacing
> * **A** - *Age* of the mother
> * **B** - *Breastfeeding* practices (or lack thereof)
> * **Y** - *Young* age at marriage
> * **C** - *Cultural* habits & *Caste* dynamics
> * **R** - *Repeated* pregnancies (High parity)
> * **I** - *Infections* & *Illiteracy*
> * **E** - *Economic* status
> * **S** - *Sanitation* & *Sex* of the child

---

### **Preventive Measures for Infant Mortality**

Since the etiology of infant mortality is multifactorial, it requires a multipronged prevention strategy.

#### **1. Direct Medical and Health Interventions**
* **Prenatal Nutrition:** Providing supplementary food, calories, and Iron/Folic acid to pregnant women prevents maternal anemia and low birth weight in infants.
* **Prevention of Infection:** 
  * Administration of two doses of Tetanus Toxoid (TT) to expectant mothers prevents neonatal tetanus. 
  * Universal Immunization Programme (UIP) to protect infants from vaccine-preventable diseases (e.g., Polio, DPT, Measles, BCG).
* **Promotion of Breastfeeding:** Early initiation and exclusive breastfeeding for the first 6 months act as a profound safeguard against gastrointestinal and respiratory infections.
* **Growth Monitoring:** Regular weighing and tracking on "Road-to-Health" growth charts allow for early detection of growth faltering and malnutrition.
* **Primary Health Care & Clean Deliveries:** Promoting institutional deliveries or ensuring home deliveries are conducted by trained attendants utilizing the **"5 Cleans"** (*clean hands, clean surface, clean cord tie, clean cord cut, clean cord stump*). 
* **Specialized Neonatal Care:** Establishing Special Care Baby Units (SCBUs) for preterm and low-birth-weight babies, and ensuring prompt referral services.

#### **2. Indirect Socio-demographic Interventions**
* **Family Planning:** Encouraging a small family norm and adequate birth spacing (at least 2 to 3 years between births) significantly curtails IMR.
* **Environmental Sanitation:** Provision of a safe drinking water supply, proper disposal of excreta, and better housing mitigate the spread of lethal diarrhoeal and respiratory pathogens.
* **Socio-economic Development & Education:** Improving female literacy is a major driving force for health. Educated mothers delay childbearing, space their pregnancies, and utilize healthcare services more efficiently.

---

### **Clinical Relevance**
Infant Mortality Rate is universally regarded not merely as a core indicator of the health status of a community, but also as a powerful proxy for the overall socio-economic development and the effectiveness of Maternal and Child Health (MCH) services. A declining IMR points directly to the success of primary healthcare penetration, sanitation, and female empowerment.

> [!warning] Diagram Alert
> Flowchart illustrating the multifaceted approach to reducing infant mortality through integrated prenatal, intranatal, postnatal, and socio-economic interventions.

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
