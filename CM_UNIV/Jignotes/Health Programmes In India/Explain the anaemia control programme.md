---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 240
---

# Explain the anaemia control programme

# Anaemia Control Programmes in India: Anaemia Mukt Bharat (AMB)

The National Nutritional Anaemia Prophylaxis Programme (NNAPP) was initially launched in 1970. Over the years, it evolved into the National Iron Plus Initiative (NIPI) and is currently implemented as **Anaemia Mukt Bharat (AMB)** under the POSHAN Abhiyaan (launched in 2018). 

**Primary Target:** To reduce the prevalence of anaemia by **3% points per year** among children, adolescents, and women in the reproductive age group (15-49 years) between 2018 and 2022.

> [!warning] Diagram Alert
> Flowchart illustrating the 6x6x6 strategy of Anaemia Mukt Bharat depicting the 6 Beneficiaries, 6 Interventions, and 6 Institutional Mechanisms

### The Core 6x6x6 Strategy
The AMB strategy is built on a highly structured **6x6x6 framework** targeting specific populations through designated interventions and mechanisms.

#### 1. Six Beneficiaries
*Mnemonic to remember the 6 beneficiaries:* **<u>P</u>**laying **<u>C</u>**hildren **<u>A</u>**nd **<u>W</u>**omen **<u>P</u>**refer **<u>L</u>**udo!
1. **<u>P</u>**re-school children (6–59 months)
2. **<u>C</u>**hildren (5–9 years)
3. **<u>A</u>**dolescent girls and boys (10–19 years)
4. **<u>W</u>**omen of Reproductive Age (WRA) (15–49 years, non-pregnant/non-lactating)
5. **<u>P</u>**regnant women
6. **<u>L</u>**actating women (of 0-6 months child)

#### 2. Six Interventions
*Mnemonic for 6 interventions:* **<u>P</u>**lease **<u>D</u>**on't **<u>B</u>**ite **<u>T</u>**he **<u>F</u>**at **<u>N</u>**urse!
1. **<u>P</u>**rophylactic Iron and Folic Acid (IFA) supplementation.
2. **<u>D</u>**eworming (Periodic Albendazole administration).
3. **<u>B</u>**ehaviour Change Communication (BCC) campaigns (e.g., ensuring delayed cord clamping by 3 minutes, promoting iron-rich diets).
4. **<u>T</u>**esting and treatment of anaemia using digital methods and point-of-care tools.
5. **<u>F</u>**ortified foods with Iron and Folic Acid (mandatory provision in government-funded public health programmes).
6. **<u>N</u>**on-nutritional causes of anaemia addressed in endemic pockets (special focus on *Malaria, Haemoglobinopathies, and Fluorosis*).

#### 3. Six Institutional Mechanisms
1. Inter-ministerial coordination.
2. National Anaemia Mukt Bharat Unit.
3. National Centre of Excellence and Advanced Research on Anaemia Control.
4. Convergence with other ministries.
5. Strengthening supply chain and logistics.
6. Anaemia Mukt Bharat Dashboard and digital portal for monitoring.

---

### Prophylactic IFA Supplementation Regimen 
This is the most critical component for examinations. The dosage and colour coding are age-specific.

| Target Group | Elemental Iron | Folic Acid | Frequency | Formulation / Colour Code |
| :--- | :--- | :--- | :--- | :--- |
| **Children (6–59 months)** | 20 mg | 100 mcg | **Biweekly** | **Syrup** (Bottle with auto-dispenser) |
| **Children (5–9 years)** | 45 mg | 400 mcg | **Weekly** | **<u>Pink</u>** colour, sugar-coated tablet |
| **Adolescents (10–19 years)** | 60 mg | 500 mcg | **Weekly** | **<u>Blue</u>** colour, sugar-coated tablet |
| **WRA (20–49 years)** | 60 mg | 500 mcg | **Weekly** | **<u>Red</u>** colour, sugar-coated tablet |
| **Pregnant & Lactating Women** | 60 mg | 500 mcg | **Daily** | **<u>Red</u>** colour, sugar-coated tablet |

*Note for Pregnant Women:* IFA tablets should be started from the **4th month** of pregnancy, continued for a minimum of **180 days during pregnancy**, and **180 days post-partum** (lactation).

### Deworming Schedule under AMB
Administered biannually (twice a year) on **National Deworming Days** (10th February & 10th August) to eliminate hookworm-induced blood loss.

*   **12–24 months:** 200 mg Albendazole ($\frac{1}{2}$ tablet).
*   **24 months–19 years & WRA:** 400 mg Albendazole (1 full tablet).
*   **Pregnant women:** One dose of 400 mg Albendazole *after* the 1st trimester (preferably in the 2nd trimester).

---

### 🚨 Clinical Relevance: Management of Anaemia in Pregnancy
If a pregnant female is clinically diagnosed with anaemia, the management shifts from *prophylaxis* to *therapeutic* intervention:

*   **Mild to Moderate Anaemia (7.0 – 10.9 g/dL):** 
    *   Prescribe **2 IFA tablets daily** (i.e., 120 mg elemental iron + 1000 mcg folic acid).
    *   If the patient is *intolerant to oral IFA*, has *high risk*, or shows *non-compliance*, switch to **IV Iron Sucrose** or **IV Ferric Carboxy Maltose (FCM)**.
*   **Severe Anaemia (<7.0 g/dL):** 
    *   Requires **urgent hospitalization**.
    *   Treated with IV Iron infusion and/or Blood Transfusion depending on the exact haemoglobin levels and period of gestation.

***Contraindications for IFA Prophylaxis:*** 
*Do not* prescribe IFA supplements during acute illnesses (fever, diarrhoea, pneumonia), severe acute malnutrition (SAM) during the stabilization phase, or to patients with known Thalassemia Major (due to the risk of iron overload from recurrent transfusions). Thalassemia patients should *only* receive Folic Acid supplementation.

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
