---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 241
---

# Diseases screened for children and new born under

### **Rashtriya Bal Swasthya Karyakram (RBSK)**

**RBSK** is a landmark initiative under the National Health Mission (NHM) aimed at early identification and early intervention for children from birth to 18 years. The core principle of the program is to screen children for the **"4 D's"**.

**Mnemonic to remember the 4 D's:** 
*“<u>**D**</u>octors <u>**D**</u>emand <u>**D**</u>elicious <u>**D**</u>onuts”*
*   **D**efects at birth
*   **D**eficiencies
*   **D**iseases in children
*   **D**evelopmental delays including disabilities

---

### **List of Diseases Screened (The 30+ Health Conditions)**

The screening encompasses a comprehensive list of health conditions. While originally 30 conditions were identified, certain endemic diseases (like Hypothyroidism, Sickle Cell Anaemia, and Beta Thalassaemia) are included optionally based on regional prevalence, bringing the total to up to 34 conditions.

| Category | Specific Health Conditions Screened |
| :--- | :--- |
| **Defects at Birth (9)** | 1. Neural Tube Defect <br> 2. Down's Syndrome <br> 3. Cleft Lip and Palate <br> 4. Talipes (Club foot) <br> 5. Developmental Dysplasia of the Hip (DDH) <br> 6. Congenital Cataract <br> 7. Congenital Deafness <br> 8. Congenital Heart Diseases <br> 9. Retinopathy of Prematurity (ROP) |
| **Deficiencies (5)** | 10. Anaemia (especially severe anaemia) <br> 11. Vitamin A Deficiency (Bitot’s spots) <br> 12. Vitamin D Deficiency (Rickets) <br> 13. Severe Acute Malnutrition (SAM) <br> 14. Goitre |
| **Childhood Diseases (6)** | 15. Skin conditions (Scabies, Fungal infections, Eczema) <br> 16. Otitis Media <br> 17. Rheumatic Heart Disease (RHD) <br> 18. Reactive Airway Disease <br> 19. Dental Caries <br> 20. Convulsive Disorders |
| **Developmental Delays & Disabilities (10+)** | 21. Vision Impairment <br> 22. Hearing Impairment <br> 23. Neuro-motor Impairment <br> 24. Motor Delay <br> 25. Cognitive Delay <br> 26. Language Delay <br> 27. Behaviour Disorder (Autism) <br> 28. Learning Disorder <br> 29. Attention Deficit Hyperactivity Disorder (ADHD) <br> 30. *Optional/Endemic:* Congenital Hypothyroidism, Sickle Cell Anaemia, Beta Thalassaemia |

---

### **Screening Strategy and Implementation**

The target group spans an estimated 27 crore children across the country, managed through a highly structured, age-specific screening mechanism.

**1. For Newborns (0 to 6 Weeks):**
*   *Facility-Based Screening:* Conducted at public health facilities (delivery points) by existing Medical Officers, Gynaecologists, or ANMs before discharge.
*   *Community-Based Screening:* Conducted at home by Accredited Social Health Activists (ASHAs) using a pictorial reference toolkit during routine home visits up to 6 weeks of age.

**2. For Pre-school Children (6 Weeks to 6 Years):**
*   Screening is conducted at the **Anganwadi Centres** by dedicated **Mobile Health Teams (MHTs)** at least twice a year.

**3. For School-going Children (6 Years to 18 Years):**
*   Screening is conducted at Government and Government-aided schools by dedicated **Mobile Health Teams** at least once a year. 
*   *Note:* The Mobile Health Team typically comprises 2 AYUSH Medical Officers (1 male, 1 female), 1 ANM/Staff Nurse, and 1 Pharmacist.

> [!warning] Diagram Alert
> Flowchart showing the three tiers of RBSK screening: Newborns (0-6 weeks) -> Screened by Delivery Point Staff/ASHA. Pre-schoolers (6 wks-6 yrs) -> Screened at Anganwadi by Mobile Health Teams. School Children (6-18 yrs) -> Screened at Govt. Schools by Mobile Health Teams. All pathways converging into a central "Referral to DEIC" box.

---

### **Clinical Relevance & Referral Linkage**

**The DEIC (District Early Intervention Center):** 
Once a child is screened and a defect or delay is identified, they are referred to the DEIC. The 0–6 years age group is specifically managed at the DEIC level, while the 6–18 years age group is managed through existing public health facilities. 

*   **Clinical Impact:** Early identification prevents lifelong disability and reduces out-of-pocket expenditure for families. The program ensures that necessary treatments, including surgical interventions for congenital anomalies (like cleft lip/palate or club foot), are delivered at **zero cost** to the family.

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
