---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 288
---

# Describe the medical causes and social factors influencing

### **Infant Mortality in India: Causes, Factors, and Preventive Measures**

Infant mortality is a highly sensitive index of the health and living standards of a population, as well as the effectiveness of Maternal and Child Health (MCH) services. It is defined as the number of deaths of children under one year of age per 1,000 live births in a given year.

#### **Medical Causes of Infant Mortality**
The medical causes of infant mortality are broadly divided into neonatal (0-4 weeks) and post-neonatal (1-12 months) causes. Neonatal mortality is primarily driven by *endogenous* factors, whereas post-neonatal mortality is dominated by *exogenous* (environmental and nutritional) factors.

| **Neonatal Mortality (0–4 weeks)** | **Post-neonatal Mortality (1–12 months)** |
| :--- | :--- |
| **Low birth weight (LBW) and prematurity** (Most common cause in India) | Diarrhoeal diseases |
| Birth injury and difficult labour | Acute respiratory infections (ARI) |
| Sepsis | Malnutrition |
| Congenital anomalies | Other communicable diseases |
| Haemolytic diseases of the newborn | Congenital anomalies |
| Conditions of placenta and cord | Accidents |
| Diarrhoeal diseases and ARI | |
| Tetanus | |

---

#### **Factors Influencing Infant Mortality**
Infant mortality is driven by the interaction of multiple biological, economic, and socio-cultural factors.

**1. Biological Factors**
*   **Birth Weight:** Babies with a low birth weight (<2.5 kg) or high birth weight (>4 kg) are at a dramatically increased risk of mortality. 
*   **Age of the Mother:** IMR is significantly higher when the mother is very young (<19 years) or relatively older (>35 years).
*   **Birth Order:** Mortality is highest among the firstborn, lowest for the second born, and escalates rapidly after the third birth.
*   **Birth Spacing:** Repeated pregnancies with short intervals (<24 months) cause maternal anaemia and malnutrition, leading to higher IMR.
*   **Multiple Births:** Twins and higher-order multiples face a greater risk of death, largely due to LBW.

**2. Economic Factors**
*   **Socio-economic Status (SES):** There is a direct inverse relationship between SES and IMR. Mortality rates are highest in slums and poorest households, and lowest in richer residential areas.

**3. Cultural and Social Factors**
*   **Quality of Mothering & Maternal Education:** Even in extreme poverty, maternal literacy significantly reduces IMR. Educated women tend to delay marriage, space births, and utilize health services better.
*   **Breast-feeding Practices:** Early weaning and bottle-fed infants living in poor hygiene are far more prone to mortality than breast-fed infants.
*   **Sex of the Child:** In India, due to deep-rooted social neglect, female infants experience higher post-neonatal mortality than males.
*   **Quality of Health Care:** Deliveries conducted by untrained *dais* in unhygienic conditions severely elevate infant mortality risk.
*   **Brutal Habits and Customs:** Harmful traditional practices, such as depriving the newborn of colostrum, branding the skin, or applying cow dung to the umbilical cord stump, dramatically increase the risk of neonatal tetanus and sepsis.
*   **Bad Environmental Sanitation:** Lack of safe water, poor housing, overcrowding, and improper drainage directly increase the incidence of fatal diarrhoeal and respiratory infections.

> [!warning] Diagram Alert
> A web of causation flowchart illustrating the interplay between Social Factors (illiteracy, poverty, customs) leading to Biological Factors (low birth weight, high parity), ultimately culminating in Medical Causes (sepsis, diarrhea, ARI) that result in Infant Mortality.

---

#### **Preventive and Social Measures**
Reducing IMR requires a multipronged approach addressing both medical vulnerabilities and socio-economic determinants.

*   **Prenatal Nutrition:** Supplementing pregnant women with an extra 500 kcal and 10g of protein during the last trimester significantly improves birth weights, thereby reducing neonatal mortality.
*   **Prevention of Infection:** Expanding the Universal Immunization Programme (UIP) to protect infants and expectant mothers against vaccine-preventable diseases (e.g., neonatal tetanus, measles) is critical.
*   **Promotion of Breast-feeding:** Exclusive breast-feeding acts as a vital safeguard against gastrointestinal and respiratory infections, as well as protein-energy malnutrition.
*   **Growth Monitoring:** Monthly weighing and the use of the "Road-to-Health" chart help in the early identification of infants at risk of malnutrition so corrective steps can be taken immediately.
*   **Family Planning:** Promoting small family norms and advocating for a longer spacing interval between pregnancies drastically improves child survival.
*   **Environmental Sanitation:** Ensuring the provision of safe drinking water and proper disposal of waste protects infants from lethal waterborne and vector-borne diseases.
*   **Primary Health Care (PHC) Provision:** Equipping PHCs for essential obstetric and newborn care, training local *dais*, and establishing Special Care Baby Units for babies weighing <2000g ensures high-risk infants are managed properly.
*   **Socio-economic Development & Female Education:** The ultimate long-term solution lies in improving female literacy, raising the age of marriage, and overall community development. 

> **💡 Mnemonic for Preventive Measures of IMR:**  
> **"PIGS Can Fly Safely"**
> *   **P**renatal nutrition
> *   **I**nfection prevention (Immunization)
> *   **G**rowth monitoring
> *   **S**anitation
> *   **C**are (Primary Health Care & Breastfeeding)
> *   **F**amily planning
> *   **S**ocio-economic development & education

---

#### **Clinical Relevance**
For medical officers and pediatricians, tracking IMR and understanding its root causes is essential for identifying "at-risk" infants in the community (e.g., low birth weight, artificial feeding, working mother). Clinically, recognizing that *neonatal* deaths require high-quality obstetric and newborn resuscitation facilities, whereas *post-neonatal* deaths require community-based nutritional and diarrhoeal interventions, guides the exact allocation of primary healthcare resources.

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
