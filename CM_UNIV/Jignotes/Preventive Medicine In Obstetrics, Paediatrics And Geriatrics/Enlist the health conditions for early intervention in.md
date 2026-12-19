---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 337
---

# Enlist the health conditions for early intervention in

### **Rashtriya Bal Swasthya Karyakram (RBSK): Health Conditions for Early Intervention**

Launched in February 2013, the Rashtriya Bal Swasthya Karyakram (RBSK) is a vital initiative under the National Rural Health Mission (NRHM). It provides comprehensive child health screening and early intervention services for children from **birth to 18 years** of age. 

The core focus of RBSK is the early detection and management of the **"4 D's"**.

> **🧠 Mnemonic for the 4 D's of RBSK:**
> *"<u>**D**</u>octors <u>**D**</u>efeat <u>**D**</u>readful <u>**D**</u>isorders"*
> *   **D**efects at birth
> *   **D**eficiencies
> *   **D**iseases in children
> *   **D**evelopmental delays including disabilities

---

### **List of Identified Health Conditions (The 30 Conditions)**

Under RBSK, a total of 30 specific health conditions (plus 3 optional endemic conditions) are targeted for free screening, early detection, and management.

| Category | Specific Health Conditions |
| :--- | :--- |
| **Defects at Birth** | 1. Neural tube defect<br>2. Down's Syndrome<br>3. Cleft Lip & Palate / Cleft palate alone<br>4. Talipes (Club foot)<br>5. Developmental dysplasia of the Hip<br>6. Congenital cataract<br>7. Congenital deafness<br>8. Congenital heart diseases<br>9. Retinopathy of prematurity (ROP) |
| **Deficiencies** | 10. Anaemia (especially severe anaemia)<br>11. Vitamin A deficiency (Bitot's spots)<br>12. Vitamin D deficiency (Rickets)<br>13. Severe acute malnutrition (SAM)<br>14. Goitre |
| **Diseases of Childhood** | 15. Skin conditions (scabies, fungal infection, and eczema)<br>16. Otitis media<br>17. Rheumatic Heart Disease (RHD)<br>18. Reactive Airway Disease<br>19. Dental caries<br>20. Convulsive disorders |
| **Developmental Delays & Disabilities** | 21. Vision impairment<br>22. Hearing impairment<br>23. Neuro-motor impairment<br>24. Motor delay<br>25. Cognitive delay<br>26. Language delay<br>27. Behaviour disorder (Autism)<br>28. Learning disorder<br>29. Attention Deficit Hyperactivity Disorder (ADHD) |
| ***Optional / Regional Conditions*** | 30. Congenital Hypothyroidism, Sickle Cell Anaemia, Beta Thalassaemia (States may include these based on high geographical prevalence) |

---

### **Implementation and Screening Strategy**

To effectively capture these 4 D's, screening is strategically divided into distinct age groups and facilities:

1.  **Newborns (Facility-based):** Screening by existing health manpower (ANMs, Medical Officers/Gynaecologists) at designated delivery points.
2.  **0 - 6 Weeks (Community-based):** Screening at home by Accredited Social Health Activists (**ASHAs**) during routine home visits for newborn care. They use a pictorial reference book to identify gross birth defects. 
3.  **6 Weeks - 6 Years:** Screening is conducted at the *Anganwadi centres* at least twice a year by dedicated Mobile Health Teams.
4.  **6 - 18 Years:** Screening of children enrolled in Government and Government-aided schools by dedicated Mobile Health Teams, at least once a year.

> [!warning] Diagram Alert
> Flowchart illustrating the 4-tier screening strategy of RBSK: Delivery points -> ASHA home visits -> Anganwadi centers -> Government Schools, converging into the District Early Intervention Center (DEIC).

---

### **🏥 Clinical Relevance & Public Health Impact**

*   **Zero-Cost Management:** Once a child is screened and referred (from school, Anganwadi, or home), necessary treatment or surgical intervention is delivered at absolutely zero cost to the family.
*   **The DEIC Link:** The *District Early Intervention Center (DEIC)* acts as the central referral hub for managing conditions specifically for the 0-6 years age group, ensuring specialized care like club foot correction or congenital heart surgeries.
*   **Preventing Permanent Disability:** Early screening for conditions like *Retinopathy of Prematurity (ROP)* in premature infants or *Congenital deafness* prevents permanent, lifelong disabilities and ensures timely rehabilitative integration. Integrating leprosy and TB screening has also recently been added to improve broad-spectrum community protection.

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
