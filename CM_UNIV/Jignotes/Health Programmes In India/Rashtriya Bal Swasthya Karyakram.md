---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 236
---

# Rashtriya Bal Swasthya Karyakram

# Rashtriya Bal Swasthya Karyakram (RBSK)

The **Rashtriya Bal Swasthya Karyakram (RBSK)** is a major flagship initiative launched in **<u>February 2013</u>** under the National Rural Health Mission (NRHM). It aims to provide comprehensive childcare, early detection, and free management of specifically identified health conditions. 

The program targets an estimated **27 crore children** across India in the age group of **0 to 18 years**.

### The Core Strategy: The "4 D’s"
RBSK is strategically built around the early detection and intervention of the **4 D's** prevalent in children. 

> **💡 Funny Mnemonic to remember the 4 D's:** 
> "*<u>D</u>octors <u>D</u>espise <u>D</u>iaper <u>D</u>isasters!*"
> *   **D**efects at birth
> *   **D**eficiencies
> *   **D**iseases (Childhood)
> *   **D**evelopmental delays including disabilities

### Target Beneficiaries & Screening Mechanisms
The screening is implemented at three primary levels based on the child's age group, utilizing both facility-based and community-based approaches:

1. **Newborns (0 - 6 weeks):** 
   *   *Facility-based:* Screening for birth defects during institutional deliveries by existing Medical Officers, Gynaecologists, and ANMs.
   *   *Community-based:* Home screening by **Accredited Social Health Activists (ASHAs)** during routine postnatal home visits up to 6 weeks of age. *Note: ASHAs are provided with a special tool kit containing a pictorial reference book to easily identify gross birth defects.*
2. **Toddlers & Pre-schoolers (6 weeks - 6 years):** 
   *   Screened at the **Anganwadi Centres** by dedicated Mobile Health Teams (MHTs).
   *   Frequency: At least **<u>twice a year</u>**.
3. **School-aged Children (6 - 18 years):** 
   *   Screened at **Government and Government-aided schools** by dedicated Mobile Health Teams.
   *   Frequency: At least **<u>once a year</u>**.

> [!warning] Diagram Alert
> Flowchart depicting the multi-level screening process of RBSK (Newborns at Home/Facility ➔ 6wks-6yrs at Anganwadi ➔ 6-18yrs at Schools), culminating in referral to the District Early Intervention Center (DEIC)

### Composition of the Dedicated Mobile Health Team (MHT)
For screening children at Anganwadis and Schools, a dedicated mobile team operates at the block level. The ideal composition of this team includes:
*   **Two AYUSH Medical Officers** (1 Male, 1 Female)
*   **One ANM / Staff Nurse**
*   **One Pharmacist**

### Identified Health Conditions Under RBSK
The program covers **30 core health conditions**, with flexibility for states to add region-specific optional diseases. Recently, tuberculosis and leprosy have also been integrated into the screening. 

| Category | Targeted Health Conditions |
| :--- | :--- |
| **Defects at Birth** | Neural tube defect, Down's Syndrome, Cleft lip and palate, Talipes (club foot), Developmental dysplasia of the hip, Congenital cataract, Congenital deafness, Congenital heart diseases, Retinopathy of prematurity. |
| **Deficiencies** | Anemia (especially severe), Vitamin A deficiency (Bitot’s spots), Vitamin D deficiency (Rickets), Severe acute malnutrition (SAM), Goitre. |
| **Childhood Diseases** | Skin conditions (scabies, fungal infections, eczema), Otitis media, Rheumatic Heart Disease (RHD), Reactive Airway Disease, Dental caries, Convulsive disorders. |
| **Developmental Delays & Disabilities** | Vision impairment, Hearing impairment, Neuro-motor impairment, Motor delay, Cognitive delay, Language delay, Behaviour disorder (Autism), Learning disorder, Attention Deficit Hyperactivity Disorder (ADHD). |
| **Optional/Added Diseases** | Congenital Hypothyroidism, Sickle Cell Anemia, Beta Thalassemia, Tuberculosis, Leprosy. |

### Management & Referral Linkages
Early identification is futile without timely intervention. Therefore, RBSK establishes a highly organized referral network:
*   **District Early Intervention Center (DEIC):** Children in the **0-6 years** age group who screen positive are explicitly managed at the DEIC. The DEIC provides specialized, comprehensive care under one roof.
*   **Public Health Facilities:** Children in the **6-18 years** age group are managed through the existing public health infrastructure (CHCs, District Hospitals).
*   **Financial Protection:** Once a child is screened and referred, it is strictly ensured that all necessary treatments, surgeries (e.g., cleft lip repair, club foot correction), and interventions are delivered at **<u>zero cost</u>** to the family.

### 🩺 Clinical Relevance
*By catching diseases in the pre-pathogenic or early pathogenesis phase, RBSK prevents lifelong morbidity.* For instance, identifying **Congenital Hypothyroidism** in the neonatal period and initiating thyroxine replacement therapy immediately prevents severe and irreversible mental retardation (cretinism). Similarly, screening preterm babies for **Retinopathy of Prematurity (RoP)** allows for timely laser therapy, preventing permanent childhood blindness.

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
