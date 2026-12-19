---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 329
---

# What are the functions of under five clinics

Under-five clinics are designed to provide comprehensive, packaged health care to children under five years of age under one roof. Unlike the older "Well Baby Clinics" which were strictly restricted to preventive pediatrics, under-five clinics integrate *preventive, promotive, curative, and rehabilitative* health care services. 

> [!warning] Diagram Alert
> Symbol of the Under-Fives Clinic depicting a triangle with four inner components (Care in illness, Preventive care, Family planning, Growth monitoring) surrounded by an outer border representing Health education.

### **The Five Pillars of the Under-Five Clinic (Based on its Emblem)**
The emblem of the clinic is a triangle with distinct regions, each representing a core component of the services provided:
1. **<u>Care in Illness (The Apex)</u>:** Diagnosis and prompt treatment of acute and chronic illnesses (e.g., pneumonia, diarrhea), provision of X-ray and laboratory services, and referral of sick children.
2. **<u>Preventive Care</u>:** Timely physical examinations, **immunization** against vaccine-preventable diseases, nutritional surveillance, and oral rehydration therapy (ORT). 
3. **<u>Growth Monitoring</u>:** Serial weighing of the child (monthly in the 1st year, every 2 months from 1–3 years, and every 3 months in the 4th and 5th years). It also includes measuring height and mid-arm circumference to plot on a growth chart.
4. **<u>Family Planning</u>:** Mothers are highly receptive to family planning advice during early puerperium and lactation. Counseling is provided on various contraceptive options to ensure adequate birth spacing, which directly benefits child health.
5. **<u>Health Education (The Outer Border)</u>:** The border touching all other areas signifies that education encompasses every aspect of the clinic. Mothers are educated on breastfeeding, child care, hygiene, and nutrition.

> **Mnemonic to remember the 5 Pillars:**
> **C**hildren **P**lay **G**ames **F**or **H**ealth
> *   **C** = **C**are in illness
> *   **P** = **P**reventive care
> *   **G** = **G**rowth monitoring
> *   **F** = **F**amily planning
> *   **H** = **H**ealth education

---

### **Specific Functions of the Under-Five Clinic**
To effectively execute the above pillars, the clinic staff performs the following day-to-step tasks:
*   **Registration:** Registering all infants and toddlers and preparing a specific under-five health card.
*   **Medical Check-ups:** Conducting scheduled health check-ups (by a medical officer or MCH staff) to verify normal growth and development.
*   **Data Recording:** Regular recording of anthropometric data (weight, height, etc.).
*   **Nutritional Supplementation:** Distributing supplementary food, Vitamin A solution, and Iron-Folic Acid (IFA) drops/tablets.
*   **Immunization:** Administering routine vaccines as per the National Immunization Schedule.
*   **Early Detection & Treatment:** Promptly identifying and treating communicable diseases, non-communicable diseases, or congenital defects.
*   **Referral Services:** Sending complicated cases to specialists or higher centers.
*   **Mothercraft Training:** Educating mothers on correct child feeding practices, weaning, and hygiene.
*   **Family Planning Advice:** Counseling parents on limiting family size and spacing births.
*   **Vital Statistics:** Reporting all registered children and health data to the health assistant to update vital statistics records.

> **Mnemonic for the Functions:**
> **MR. GRINT**'s **F**amily
> *   **M** = **M**edical check-ups
> *   **R** = **R**egistration & **R**eporting
> *   **G** = **G**rowth tracking
> *   **R** = **R**eferrals
> *   **I** = **I**mmunization
> *   **N** = **N**utritional supplements (Vitamin A, IFA)
> *   **T** = **T**reatment & early detection
> *   **F** = **F**amily planning & mothercraft

---

### **Clinical Relevance**
*   **Reducing Mortality:** In India, nearly 50% of total deaths occur in children under five. The comprehensive approach of these clinics is a direct and targeted intervention to drastically reduce the **Under-Five Mortality Rate (U5MR)** and infant mortality.
*   **Early Warning System:** Routine growth monitoring acts as a diagnostic tool. A flattening or downward trend on the child's growth chart signals growth faltering long before clinical signs of severe Protein-Energy Malnutrition (PEM) appear, allowing for early, life-saving interventions. 
*   **Opportunistic Healthcare:** Integrating family planning services into child illness and immunization visits utilizes a "captive audience" approach—mothers are far more likely to adopt spacing methods when they are already actively engaging with the healthcare system for their baby's well-being.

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
