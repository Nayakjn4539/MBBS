---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 100.7
Date: 2026-06-19
Time: 20:38
video link:
---
# Rashtriya Bal Swasthya Karyakram (RBSK)

**Launch Date:** February 2013 **Parent Ministry:** Ministry of Health & Family Welfare (MoHFW) under the umbrella of the **National Health Mission (NHM)**. **Core Objective:** To improve the overall quality of life of children through early detection and free management of the **4 D's**.

### Beneficiaries and Target Group
An estimated 27 crore children are targeted for coverage across India in a phased manner.

1. **0 to 6 Years:** Children residing in rural areas and urban slums (screened at Anganwadi Centres).
2. **6 to 18 Years:** Children enrolled in Government and Government-aided schools.

>[!Warning] Diagram alert: 
>Flowchart depicting the three-tiered screening mechanism of RBSK for newborns, pre-school (Anganwadi), and school-going children leading to referral at DEIC

### The 4 D's of RBSK (Health Conditions Covered)

The programme initially covered 30 conditions, which was later expanded to **34 specific health conditions** (newly added include congenital hypothyroidism, sickle cell anaemia, beta-thalassemia, Tuberculosis, and Leprosy).

> **Mnemonic for the 4 D's of RBSK:** **"D**octors **D**etect **D**iseases & **D**elays"
> 
> - **D**efects at birth
> - **D**eficiencies
> - **D**iseases of childhood
> - **D**evelopmental delays including disabilities

|Category|Key Conditions Screened|
|:--|:--|
|**Defects at Birth**|Neural tube defects, Down's syndrome, Cleft lip & palate, Talipes (club foot), Developmental dysplasia of the hip, Congenital cataract, Congenital deafness, Congenital heart diseases, Retinopathy of prematurity.|
|**Deficiencies**|Severe acute malnutrition (SAM), Goitre, Anaemia (especially severe), Vitamin A deficiency (Bitot's spots), Vitamin D deficiency (Rickets).|
|**Diseases of Childhood**|Skin conditions (Eczema, Scabies, fungal), Otitis Media, Rheumatic heart disease, Reactive airway disease, Dental conditions, Convulsive disorders, TB, Leprosy.|
|**Developmental Delays & Disabilities**|Vision & hearing impairment, Neuro-motor impairment, Cognitive & Language delays, Autism, Learning disorders, Attention deficit hyperactivity disorder (ADHD).|

### Programme Implementation and Screening Mechanism

The screening is decentralized and done at multiple levels based on the age of the child:

**1. Newborn Screening (0-6 weeks):**
- _Facility-based:_ Conducted at public health facilities (designated delivery points) by existing medical officers, ANMs, and gynaecologists.
- _Community-based:_ Conducted at home by **ASHAs** during routine home visits till 6 weeks of age using a pictorial reference toolkit.

**2. Anganwadi Centre-based Screening (6 weeks to 6 years):**
- Screening is conducted by dedicated **Mobile Health Teams**.
- _Frequency:_ At least **twice a year**.

**3. School-based Screening (6 to 18 years):**
- Screening is done in Government and Govt-aided schools by dedicated **Mobile Health Teams**.
- _Frequency:_ At least **once a year**.

### Mobile Health Team Composition
Each dedicated mobile health team operating at the block level consists of exactly 4 members:

- **AYUSH Medical Officers:** Two (1 Male, 1 Female)
- **ANM / Staff Nurse:** One
- **Pharmacist:** One

### Clinical Relevance & Referral Pathway
- **District Early Intervention Centre (DEIC):** Once a child is screened and suspected of having any of the 4 D's, they are referred to the DEIC established at the District Hospital level.
- _Role of DEIC:_ It acts as the nodal referral linkage, especially for the 0-6 years age group, providing comprehensive interdisciplinary care. For children aged 6-18 years, management is primarily done through existing public health facilities.
- _Financial Coverage:_ It is strictly mandated that necessary treatment/intervention is delivered at **100% zero cost** to the family, fulfilling the promise of universal health coverage for the vulnerable pediatric demographic.
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
