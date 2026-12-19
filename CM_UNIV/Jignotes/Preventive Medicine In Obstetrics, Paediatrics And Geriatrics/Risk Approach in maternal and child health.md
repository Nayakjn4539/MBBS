---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 323
---

# Risk Approach in maternal and child health

### **Risk Approach in Maternal and Child Health (MCH)**

The **Risk Approach** is a highly effective *managerial tool* designed for the optimal use of scarce healthcare resources to improve Maternal and Child Health (MCH) care. 

The central purpose of the risk approach is to provide **"something for all, but more for those in need—in proportion to the need"**. It is based on the early detection of mothers and children with high-risk factors who require additional and skilled care, including hospitalization, while continuing to provide essential, basic care to the rest of the population. 

> [!warning] Diagram Alert
> Flowchart illustrating the Risk Approach Triage: General Population → Screening → Segregation into Low Risk (Routine Essential Care) and High Risk (Specialized Care & Hospitalization)

---

### **1. Identification of High-Risk Mothers**
The core strategy involves screening a large group of antenatal mothers to identify those who are "at-risk" of developing complications, ensuring they receive specialized care from medical officers or obstetricians.

**Mnemonic to remember High-Risk Mothers:** **<u>ABCDEFGH</u>**
*(A simple, alphabetic checklist to ensure you never miss a risk factor during an exam!)*

*   **A - <u>A</u>naemia:** Severe anaemia in pregnancy.
*   **B - <u>B</u>ad Obstetric History:** Previous stillbirth, intrauterine death (IUD), three or more spontaneous consecutive abortions, or history of manual removal of placenta.
*   **C - <u>C</u>aesarean:** History of previous caesarean section or instrumental delivery.
*   **D - <u>D</u>iseases (Systemic):** Pregnancy associated with general medical conditions like cardiovascular disease, kidney disease, diabetes, tuberculosis, liver disease, malaria, asthma, HIV, or STIs. Includes mothers undergoing treatment for infertility.
*   **E - <u>E</u>lderly & <u>E</u>xtended:** 
    *   Elderly primi (30 years and over).
    *   Elderly grandmultiparas (parity > 5).
    *   Extended/Prolonged pregnancy (14 days past the expected date of delivery).
*   **F - <u>F</u>oetal Issues:** Multiple pregnancies (twins), hydramnios, and malpresentations (breech, transverse lie, etc.).
*   **G - <u>G</u>rowth Restricted Mother:** Short-statured primigravida (140 cm and below).
*   **H - <u>H</u>ypertension & <u>H</u>aemorrhage:** Pre-eclampsia, eclampsia, antepartum haemorrhage, and threatened abortion.

---

### **2. Identification of "At-Risk" Infants and Children**
Just like mothers, children face biological and social hazards that can arrest their physical and mental development. Early identification minimizes childhood morbidity and mortality.

**Mnemonic to remember At-Risk Infants:** **<u>WATCH</u>**
*(Keep a close **WATCH** on these vulnerable babies!)*

*   **W - <u>W</u>eight Issues:** 
    *   Low Birth Weight (< 2.5 kg).
    *   Weight below 70% of the expected standard (Grade II and III malnutrition).
    *   Failure to gain weight during three successive months.
*   **A - <u>A</u>rtificial Feeding:** Deprives the infant of maternal antibodies and increases infection risk.
*   **T - <u>T</u>wins:** Multiple births are inherently at a higher risk of malnutrition and mortality.
*   **C - <u>C</u>hronic / Severe Infections:** Children suffering from Protein-Energy Malnutrition (PEM) and recurrent diarrhoea.
*   **H - <u>H</u>igh Birth Order & <u>H</u>ome Environment:** 
    *   Birth order of 5 or more.
    *   Working mother or a single-parent household (reduced quality of mothering).

---

### **3. Scoring the "Degrees of Risk"**
The risk approach evaluates and scores the degree of risk for each factor. This scoring is applied on a community-wide basis to determine priority activities.

| **Criteria** | **Description** |
| :--- | :--- |
| **Magnitude** | The extent and severity of the risk factor in the community. |
| **Treatability** | How responsive the condition is to medical treatment and control measures. |
| **Cost-Effectiveness** | The financial and logistical viability of alleviating human suffering caused by the risk. |
| **Community Attitude** | The level of social concern and community awareness regarding the risk factor. |

---

### **Clinical Relevance & Managerial Impact**
*   **Resource Allocation:** The risk approach departs from traditional, uniform care models. By diverting highly trained specialists (like obstetricians and paediatricians) to complicated cases, normal physiological pregnancies can be confidently managed by trained Traditional Birth Attendants (TBAs), Community Health Workers (CHWs), and ANMs.
*   **Mortality Reduction:** Efficient use of this strategy directly impacts and lowers the Maternal Mortality Ratio (MMR) and Infant Mortality Rate (IMR) by intercepting complications (like obstructed labour or eclampsia) *before* they turn fatal.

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
