---
status: Exam2
tags: []
subject: Pediatrics
topic: Immunization
up: 174
---

### **Influenza Vaccine**

**Disease Burden and Virology**
*   **[[Influenza]]** is caused by an **RNA virus** belonging to three major types: **[[Influenza\|Influenza A]]**, **Influenza B**, and **Influenza C**. 
*   **Influenza A** is classified by two key surface proteins: **Haemagglutinin** (types H1-H3, important for infectivity) and **Neuraminidase** (types N1-N2, determines viral replication). It undergoes frequent **antigenic drift** (causing seasonal flu) and periodic **antigenic shift** (causing worldwide pandemics like the **H1N1 swine flu pandemic**).
*   **Influenza B** occurs round the year and also expresses **neuraminidase**.
*   **Morbidity**: The virus accounts for a 40–45% **hospitalization rate** in children and 15% of all **acute respiratory infection** (ARI) episodes. **Mortality** is 15 times higher in children from developing countries.

---

### **Types of [[Influenza Vaccines]]**

Three main types of **influenza vaccines** are available and updated annually based on the prevalent circulating strains as recommended by the **[[World Health Organization#World Health Organization|World Health Organization]]** (WHO).

| Feature | IIV3 (Inactivated Influenza Vaccine) | IIV4 (Quadrivalent Inactivated) | LAIV4 (Live-Attenuated Influenza Vaccine) |
| :--- | :--- | :--- | :--- |
| **Type** | Killed | Killed | Live attenuated |
| **Number of Strains** | 3 (2 Influenza A, 1 Influenza B) | 4 (2 Influenza A, 2 Influenza B) | 4 (2 Influenza A, 2 Influenza B) |
| **Route of Administration** | **Intramuscular injection** (IM) or Intradermal | **Intramuscular injection** (IM) | **Intranasal spray** |
| **Minimum Age** | 6 months | 6 months | > 2 years |
| **Trade Names (Examples)** | Agripal, Vaxigrip, Fluarix | Vaxigrip Tetra, Fluarix Tetra | Nasovac |

---

### **Indications and Recommendations**

*   **IAP 2019 Recommendations**: **IIV3** or **IIV4** should be routinely offered annually to all children between 6 months and 5 years of age prior to the **influenza season**.
*   **High-Risk Groups**: Previously, the vaccine was strictly targeted at high-risk groups, and it remains highly recommended for vulnerable children, including those with:
    *   **[[Asthma]]** or **chronic lung disease** (e.g., **[[cystic fibrosis]]**)
    *   **[[Congenital heart disease]]**
    *   **[[Diabetes mellitus]]**
    *   **Renal disease**
    *   **[[Acquired Immunodeficiency Syndrome|Immunodeficiency]]** (e.g., **[[HIV  AIDS|HIV infection]]**)
*   **Pregnant Women**: Highly recommended to protect the mother from severe complications and to afford transplacental protection to infants in the first few months after birth.

#### **The Hemisphere Dilemma**
*   India falls in the **Northern Hemisphere**, but many parts possess a **tropical equatorial climate**, making the viral circulation dynamics behave like the **Southern Hemisphere**.
*   Because viral strains usually "spill" from one hemisphere to another, the most prudent clinical approach is to use the vaccine containing the "most recent strains," irrespective of hemisphere-specific designations.

---

### **Dosage and Schedule**

*   **Frequency**: Administered annually.
*   **Dose Volume**: 
    *   **Infants**: 0.25 mL/dose (IM) or 0.1 mL if given intradermally.
    *   **Children**: 0.5 mL/dose (IM).
    *   **LAIV**: 0.1 mL in each nostril.
*   **Schedule based on Age**:
    *   **6 months to 9 years**: 2 doses, given 4 weeks apart (if receiving the vaccine for the first time).
    *   **> 9 years**: Single dose.

> [!warning] Diagram Alert
> Flowchart of influenza vaccine schedule based on age and previous vaccination history

---

### **Contraindications**

**Absolute Contraindications for all influenza vaccines:**
*   Age < 6 months.
*   Presence of a **severe febrile illness**.

**Specific Contraindications for LAIV4 (Live-Attenuated Vaccine):**
*   Age < 2 years.
*   Children with **recurrent wheezing** or **asthma**.
*   Severe **nasal congestion**.
*   Known **egg allergy**.
*   Children on concurrent **antiviral medication** or **aspirin therapy**.
*   **Pregnancy**.
*   Administration of another **live vaccine** within the past 4 weeks.
*   Compromised respiratory function (e.g., in children with **neurodevelopmental disorders**).

---

### **Adverse Effects and Efficacy**

*   **Efficacy**: 
    *   Provides protection for roughly 6 months to 1 year.
    *   Over 95% of children develop protective **antibody levels** after 2 doses.
    *   The intranasal **LAIV** is noted to be slightly more efficacious than the inactivated versions.
*   **Common Adverse Events**: 
    *   Transient **local site reaction** (pain, swelling, redness).
    *   **[[Fever]]** and **malaise**.
*   **Rare/Severe Complications**:
    *   Slightly increased incidence of **[[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré syndrome]]** (GBS).
    *   **Febrile seizures**.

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
