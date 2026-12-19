---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 300
---

# Discuss the causes and prevention of infant mortality

### **Infant Mortality Rate (IMR): Definition and Significance**
Infant Mortality Rate is defined as the ratio of infant deaths (under 1 year of age) registered in a given year to the total number of live births registered in the same year, usually expressed as a rate per 1000 live births. 

**Clinical & Public Health Relevance:** IMR is universally regarded as the single most sensitive indicator of the health status of a community, the level of living standards, and the overall effectiveness of Maternal and Child Health (MCH) services.

---

### **Causes of Infant Mortality**
Infant mortality is broadly divided into two periods, each governed by a different set of factors.

| **Neonatal Mortality (0-4 Weeks)** | **Post-Neonatal Mortality (1-12 Months)** |
| :--- | :--- |
| **Low birth weight and prematurity (Most common in India)** | **Diarrhoeal diseases** |
| Birth injury and difficult labour | **Acute respiratory infections (ARI)** |
| Sepsis | Malnutrition |
| Congenital anomalies | Other communicable diseases |
| Haemolytic diseases of the newborn | Congenital anomalies |
| Conditions of the placenta and cord | Accidents |
| Tetanus (Neonatal Tetanus) | |

> [!warning] Diagram Alert
> A flowchart dividing Infant Mortality into Neonatal (0-28 days) and Post-neonatal (28 days-1 year) showing their respective endogenous (biological) and exogenous (environmental/nutritional) causes

---

### **Factors Affecting Infant Mortality**
The high IMR in India is multifactorial and is driven by an interplay of biological, socio-economic, and cultural determinants. 

**1. Biological Factors**
*   **Birth Weight:** Babies weighing <2.5 kg run a substantially higher risk of death. Nearly all infants weighing <1000 g succumb.
*   **Maternal Age:** Highest risk of infant mortality is seen in teenage mothers (<19 years) and elderly mothers (>35 years).
*   **Birth Order & Spacing:** IMR is lowest for the second child and escalates rapidly after the third birth. Birth intervals of less than 24 months drastically increase the risk of infant death.
*   **Multiple Births:** Twins or higher-order births face a greater risk due to a higher frequency of low birth weight.

**2. Socio-Cultural Factors**
*   **Quality of Mothering & Education:** Maternal illiteracy is a major barrier. Educated mothers have better access to healthcare and follow better childcare practices.
*   **Breastfeeding Practices:** Early weaning and bottle-fed infants living in poor hygiene are highly prone to infections compared to exclusively breastfed infants.
*   **Sex of the Child:** In India, post-neonatal mortality is paradoxically higher in females due to social neglect regarding nutrition and healthcare seeking.
*   **Harmful Customs:** Depriving the baby of colostrum, early weaning, frequent purgation, applying cow dung to the umbilical cord stump, and relying on untrained *dais*.

**3. Economic and Environmental Factors**
*   **Poverty & Overcrowding:** IMR is highest in slums and lower socio-economic strata.
*   **Poor Environmental Sanitation:** Lack of safe drinking water and improper excreta disposal make infants highly susceptible to fatal diarrhoeal and respiratory infections.

---

### **Prevention and Social Measures**
Since the etiology is multifactorial, reducing IMR requires a multi-pronged approach combining direct medical interventions and broad socio-economic development.

*   **Prenatal Nutrition:** Maternal malnutrition must be corrected through dietary supplementation (e.g., via ICDS schemes). Even small caloric additions in the last trimester significantly improve birth weight.
*   **Prevention of Infections:** Strict adherence to the *Universal Immunization Programme (UIP)* to protect infants against vaccine-preventable diseases, and maternal Tetanus Toxoid (TT) immunization to eradicate neonatal tetanus.
*   **Promotion of Breastfeeding:** _Exclusive breastfeeding_ for the first 6 months is the most effective safeguard against gastrointestinal and respiratory infections.
*   **Growth Monitoring:** Monthly weighing using the "Road-to-Health" chart to identify growth faltering and early malnutrition, allowing for timely intervention.
*   **Family Planning:** Promoting small family norms and spacing pregnancies by at least 3 years to ensure maternal recovery and dedicated child care.
*   **Primary Health Care & Institutional Deliveries:** Ensuring '5 Cleans' during delivery, promoting institutional deliveries through *Janani Suraksha Yojana (JSY)* and *Janani Shishu Suraksha Karyakram (JSSK)*, providing Essential Newborn Care, and establishing Special Care Baby Units (SNCUs) for low birth weight infants.
*   **Socio-economic Development:** Enhancing female literacy, improving sanitation, and providing safe drinking water are the ultimate long-term solutions for lowering IMR.

---

### **Mnemonics for Exam Preparation**

**Mnemonic to remember Prevention of Infant Mortality:**
**"BIG PANTS"**
*   **B** - **B**reastfeeding (Exclusive for 6 months)
*   **I** - **I**mmunization (UIP & maternal TT)
*   **G** - **G**rowth monitoring (Road-to-Health charts)
*   **P** - **P**rimary Health Care (Institutional deliveries via JSY/JSSK)
*   **A** - **A**ntenatal Nutrition (ICDS supplementation)
*   **N** - **N**ewborn care (Essential care & SNCUs)
*   **T** - **T**houghtful Family Planning (Birth spacing)
*   **S** - **S**anitation & Socio-economic development (Female literacy, safe water)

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
