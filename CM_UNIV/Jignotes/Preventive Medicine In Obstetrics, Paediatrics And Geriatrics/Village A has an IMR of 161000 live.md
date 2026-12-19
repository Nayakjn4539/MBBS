---
status: Exam2
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 285
---

# Village A has an IMR of 161000 live

### A) Definition of Infant Mortality Rate (IMR)

**Infant Mortality Rate (IMR)** is defined as the ratio of infant deaths (deaths of children under 1 year of age) registered in a given year to the total number of live births registered in the same year. It is universally expressed as a rate per **1000 live births**. 

**Formula:**
> **IMR** = (Number of deaths of children < 1 year of age in a year / Total number of live births in the same year) × 1000

---

### B) Comparison of IMR with the National Average

The current national average IMR for India is **28 per 1000 live births** (as per recent SRS 2020 data). 

| **Location** | **IMR (per 1000 live births)** | **Interpretation vs. National Average (28/1000)** |
| :--- | :--- | :--- |
| **Village A** | 16 | **Better than National Average:** Indicates robust maternal and child health (MCH) services, high socio-economic development, good sanitation, and high female literacy. |
| **National** | 28 | **Baseline:** Represents the current socio-economic and healthcare delivery status of the country. |
| **Village B** | 50 | **Worse than National Average:** Suggests poor healthcare access, reliance on untrained *dais*, low socio-economic status, malnutrition, or poor environmental sanitation. |

> [!warning] Diagram Alert
> Bar chart comparing the IMR of Village A (16/1000), Village B (50/1000), and the National Average of India (28/1000), visually highlighting the disparities in healthcare outcomes

---

### C) Factors Influencing Infant Mortality

The etiology of infant mortality is multifactorial and deeply intertwined with the community's environment. These factors are broadly classified into three categories:

> 💡 **Funny Mnemonic to remember the factors:** **"A BIG B**ad **C**at **D**estroyed **E**very **F**amily"
> * **A**ge of mother
> * **B**irth weight
> * **I**llegitimacy / Infections
> * **G**estation (Prematurity)
> * **B**irth spacing & order
> * **C**ultural practices (dais, cow-dung application)
> * **D**elivery by untrained personnel
> * **E**conomic status
> * **F**amily size 

**1. Biological Factors**
*   *Birth Weight:* The single most crucial determinant. Babies with low birth weight (< 2.5 kg) or extremely high birth weight (> 4 kg) are at the highest risk.
*   *Age of the Mother:* IMR is significantly higher when the mother is very young (< 19 years) or relatively older (> 35 years).
*   *Birth Order & Spacing:* Mortality is highest for the firstborn, lowest for the second, and escalates rapidly after the third birth. A birth interval of *less than 24 months* severely spikes the risk of infant death.
*   *Multiple Births & Family Size:* Twins/triplets have higher mortality due to prematurity. Larger families face a higher frequency of infections and malnutrition.

**2. Economic Factors**
*   *Socio-economic Status:* IMR is highest in slums and impoverished families due to poor housing, inadequate nutrition, and lack of access to quality healthcare.

**3. Social and Cultural Factors**
*   *Quality of Healthcare:* Reliance on untrained indigenous midwives (*dais*) and inadequate prenatal care directly spike IMR.
*   *Feeding Practices:* Early weaning, artificial/bottle feeding in unhygienic conditions, and withholding colostrum severely impact neonatal immunity.
*   *Maternal Education:* Female illiteracy is a massive barrier. Educated mothers marry later, space births, and utilize health services effectively.
*   *Gender Discrimination:* Female infants often experience higher post-neonatal mortality due to social neglect regarding nutrition and medical care.
*   *Bad Environmental Sanitation:* Lack of safe water, poor drainage, and overcrowding increase exposure to lethal gastrointestinal and respiratory pathogens.

---

### D) Preventive and Social Measures to Bring Down IMR

To reduce IMR (especially in high-risk areas like Village B), a multipronged approach addressing health, environment, and social welfare is required. 

> 💡 **Mnemonic for Preventive Measures:** **"PIGS BF"**
> * **P**rimary Health Care & Prenatal Nutrition
> * **I**mmunization
> * **G**rowth Monitoring
> * **S**anitation & Socio-economic development
> * **B**reastfeeding
> * **F**amily Planning

**1. Primary Health Care & Prenatal Nutrition**
*   **Risk Approach:** Identify high-risk mothers early and provide institutional delivery and specialized care (e.g., Special Care Baby Units for babies < 2000g).
*   **Nutrition:** Implement maternal supplementary feeding programs (e.g., via ICDS) to prevent low birth weight.

**2. Immunization & Infection Control**
*   Ensure 100% coverage under the **Universal Immunization Programme (UIP)** to protect against vaccine-preventable diseases (e.g., neonatal tetanus, measles, pertussis). 

**3. Growth Monitoring**
*   Mandatory use of "Road-to-Health" growth charts. Monthly weighing helps in the early detection of growth faltering, enabling prompt nutritional intervention.

**4. Sanitation & Socio-economic Development**
*   Improve access to safe drinking water and basic sanitation facilities to eliminate water-borne diarrheal diseases. 
*   Aggressively promote female literacy, which historically correlates with dramatic drops in IMR (e.g., the Kerala model).

**5. Breastfeeding Promotion**
*   Strictly advocate for **exclusive breastfeeding for the first 6 months** and early initiation (within 1 hour of birth). It is the most cost-effective safeguard against respiratory and gastrointestinal infections.

**6. Family Planning**
*   Educate and motivate couples on the importance of birth spacing (minimum 3 years between children) and limiting family size (two-child norm) to preserve maternal health and infant survival.

---

### 🏥 Clinical Relevance
For a medical officer or community physician, **IMR is the ultimate barometer of community health**. A high IMR (like in Village B) is a clinical red flag indicating that the primary healthcare machinery (ASHA workers, ANMs, Anganwadi centers) is failing at the grassroots level. It mandates an immediate audit of local obstetric practices, cold-chain integrity for vaccines, and community sanitation protocols to halt preventable pediatric deaths.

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
