---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 234
---

# Write a note on Anemia Mukt Bharat

### Anaemia Mukt Bharat (AMB)

The **Anaemia Mukt Bharat (AMB)** strategy was launched in 2018 under the overarching POSHAN Abhiyaan (National Nutrition Mission). It is a life-cycle based, universal approach aimed at breaking the intergenerational cycle of anaemia. 

**Core Goal:** To achieve a **3% reduction** in the prevalence of anaemia every year among key demographic groups.

> [!warning] Diagram Alert
> Flowchart depicting the 6x6x6 Strategy of Anaemia Mukt Bharat, showing three intersecting pillars: 6 Beneficiaries, 6 Interventions, and 6 Institutional Mechanisms

---

### The Core Framework: "6 x 6 x 6" Strategy
The entire programme revolves around a highly structured **6 x 6 x 6** methodology targeting physiological, nutritional, and non-nutritional causes of anaemia. 

#### 1. The Six Beneficiaries (Target Groups)
The programme targets vulnerable age groups across the human life cycle.

💡 **Mnemonic to remember the 6 Beneficiaries:** **C**ute **C**hildren **A**lways **W**in **P**laying **L**udo
*   **C**hildren (6-59 months)
*   **C**hildren (5-9 years)
*   **A**dolescents (10-19 years; boys and girls, both in and out of school)
*   **W**omen of Reproductive Age (WRA) (15-49 years / 20-49 years)
*   **P**regnant Women
*   **L**actating Mothers (0-6 months post-partum)

#### 2. The Six Interventions
AMB employs a comprehensive multi-pronged approach beyond just pills:
1.  **Prophylactic IFA Supplementation:** Age-appropriate iron and folic acid (IFA) distribution.
2.  **Deworming:** Periodic administration of Albendazole (Biannually on National Deworming Days – 10th Feb and 10th August).
3.  **Intensified Behaviour Change Communication (BCC) Campaign:** Campaign themed *"Solid body, smart mind"* focusing on:
    *   Compliance to IFA and deworming.
    *   Appropriate Infant and Young Child Feeding (IYCF) practices.
    *   Dietary diversification (iron-rich foods).
    *   <u>Ensuring delayed cord clamping</u> (by 3 minutes) at birth to increase infant iron stores.
4.  **Testing and Treatment:** Using digital methods and point-of-care testing (digital haemoglobinometers), primarily focusing on pregnant women and school-going adolescents.
5.  **Mandatory Fortification:** Provision of IFA-fortified foods (e.g., salt, rice, wheat) in government-funded public health programs (Mid-Day Meal, ICDS).
6.  **Addressing Non-Nutritional Causes:** Awareness, screening, and treatment for endemic non-nutritional causes of anaemia like *Malaria, Haemoglobinopathies (Sickle Cell, Thalassemia), and Fluorosis*.

💡 **Mnemonic to remember the 6 Interventions:** **P**revent **D**eficiency **B**y **T**esting **F**ortified **N**utrients
(* **P**rophylaxis, **D**eworming, **B**CC, **T**esting, **F**ortification, **N**on-nutritional causes *)

#### 3. The Six Institutional Mechanisms
To ensure seamless execution, the following administrative structures are utilized:
1.  Inter-ministerial convergence/coordination.
2.  National Anaemia Mukt Bharat Unit.
3.  National Centre of Excellence and Advanced Research on Anaemia Control.
4.  Convergence with other respective ministries.
5.  Strengthening supply chain and logistics.
6.  Anaemia Mukt Bharat Dashboard and digital portal (for real-time monitoring).

---

### Prophylactic IFA Dosage and Regime
Under the AMB strategy, the prophylactic dosing, frequency, and formulation have been color-coded to ensure easy identification and compliance across all groups.

| Target Group | Elemental Iron | Folic Acid | Frequency | Formulation & Color |
| :--- | :--- | :--- | :--- | :--- |
| **Children (6–59 months)** | 20 mg | 100 mcg | Bi-weekly | Liquid drops with auto-dispenser |
| **Children (5–9 years)** | 45 mg | 400 mcg | Weekly | **Pink** sugar-coated tablet |
| **Adolescents (10–19 years)** | 60 mg | 500 mcg | Weekly | **Blue** sugar-coated tablet |
| **WRA (20–49 years)** *(Non-pregnant, non-lactating)* | 60 mg | 500 mcg | Weekly | **Red** sugar-coated tablet |
| **Pregnant & Lactating Mothers** | 60 mg | 500 mcg | Daily | **Red** sugar-coated tablet |

*Note: For pregnant women, the daily red tablet is started from the 4th month of pregnancy, continued for a minimum of 180 days during pregnancy, and extended for 180 days post-partum during lactation.*

---

### Clinical Relevance 
*   **Maternal Health:** Severe anaemia (Hb < 7 g/dL) is a massive contributor to Maternal Mortality Rate (MMR) in India by increasing the risk of Congestive Heart Failure, Post-Partum Haemorrhage (PPH), and sepsis. 
*   **Foetal and Neonatal Outcomes:** Maternal anaemia correlates linearly with Low Birth Weight (LBW), prematurity, and increased perinatal mortality.
*   **Pediatric Development:** In young children, chronic iron deficiency critically impairs cognitive performance, stunts motor development, reduces IQ, and shortens attention spans leading to poor scholastic outcomes. AMB mitigates these irreversible neuro-developmental delays through aggressive early supplementation.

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
