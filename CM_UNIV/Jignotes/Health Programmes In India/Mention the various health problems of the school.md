---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 231
---

# Mention the various health problems of the school

### Health Problems of the School Child

School-aged children (usually 5–14 years) constitute a highly vulnerable group, and their health problems vary according to the local environment, culture, and socioeconomic status. The major health problems identified in Indian school children include:

| Health Problem | Prevalence / Characteristics |
| :--- | :--- |
| **Dental Ailments** | **70–90%** (Most common morbidity; especially dental caries and periodontal disease). |
| **Malnutrition** | **40–75%** (Includes Protein-Energy Malnutrition, Iron Deficiency Anemia, Vitamin A & D deficiencies). |
| **Intestinal Parasites** | **20–40%** (e.g., *Ascaris* (roundworm), *Enterobius* (pinworm), Hookworm). |
| **Infectious Diseases** | High incidence of Measles, Mumps, Diphtheria, Acute Respiratory Infections (URIs), and Enteric fevers. |
| **Skin, Eye, and Ear Diseases** | **10%** for skin diseases (Scabies, Pediculosis, Ringworm). **4–8%** for eye/ear diseases (Refractive errors, Trachoma, Otitis Media). |
| **Mental & Social Health** | Behavioral problems, juvenile delinquency, tobacco/substance abuse, and maladjustment. |
| **Accidents & Injuries** | Postural defects, falls, road traffic accidents, and sports-related injuries. |

*💡 **Clinical Relevance:** Dental caries is the most frequently detected morbidity in school-going children. Chronic intestinal parasitosis often acts synergistically with a deficient diet to precipitate severe nutritional anemia and cognitive dullness.*

***

### Objectives of School Health Service

The primary goal of a school health service is to ensure the comprehensive care of the health and well-being of children throughout their school years. 

**Mnemonic to remember the Objectives:** **P**revent **P**oor **E**ating **A**nd **H**arm
*   **P**romotion of positive health.
*   **P**revention of diseases.
*   **E**arly diagnosis, treatment, and follow-up of defects.
*   **A**wakening health consciousness in children.
*   **H**ealthful school environment (Provision of).

***

### Aspects of School Health Service

A comprehensive school health service involves multiple interconnected domains to ensure holistic child development. 

> [!warning] Diagram Alert
> A circular flowchart showing the 12 interdependent aspects of School Health Service revolving around the central theme of a "Healthy School Child"

**Mnemonic to remember the 12 Aspects:** **H**arry **P**otter **R**uns **N**orth **E**very **M**orning **F**or **D**efense, **H**erbology, **E**ducation & **H**ealth **R**ecords.

#### 1. **H**ealth Appraisal
*   **Periodic Medical Examination:** Should be done at the time of entry into the school and thereafter **once every 6 months** under newer NRHM guidelines (or every 4 years as per older guidelines). Must include physical exams, vision/hearing tests, and routine blood/urine tests.
*   **Daily Morning Inspection:** Carried out by the **class teacher** to detect unusual flushing, rashes, coryza, sore throat, or sluggishness. 

#### 2. **P**revention of Communicable Diseases
*   Well-planned routine immunization against major vaccine-preventable diseases (VPDs) like Diphtheria, Tetanus (DT/TT boosters), Typhoid, and Rubella. 
*   A cumulative immunization record must accompany the child.

#### 3. **R**emedial Measures and Follow-up
*   Medical examinations must be followed by appropriate treatment in special school health clinics at the PHC level.
*   Expert referral systems must be in place for definitive care (e.g., spectacles for refractive errors).

#### 4. **N**utritional Services
*   **Mid-Day Meal Programme (MDMP):** The school meal is a *supplement* (not a substitute) designed to provide at least **1/3rd of the daily calorie requirement** and **1/2 of the daily protein requirement**. 
*   Specific nutrient supplementation (e.g., Vitamin A prophylaxis, Iron-Folic Acid tablets, Iodine).

#### 5. **E**ye Health Services
*   **School Eye Screening (SES):** Teachers are trained to screen students initially (1 teacher per 150 students). 
*   The visual cut-off for referral to the PHC/Ophthalmic Assistant is **< 6/9** in either eye. 
*   Treatments include spectacles for refractive errors and Vitamin A for Xerophthalmia.

#### 6. **M**ental Health
*   Focuses on preventing juvenile delinquency, maladjustment, and drug addiction.
*   Vocational counsellors and psychologists help relieve classroom tedium and guide career choices.

#### 7. **F**irst-Aid and Emergency Care
*   Teachers should be trained during "Teacher Training Programmes" to provide immediate first-aid for medical emergencies (e.g., epileptic fits, colic) and minor injuries. 
*   Every school must have a fully equipped First-Aid Post.

#### 8. **D**ental Health
*   Dental check-ups must be provided at least **once a year**.
*   Emphasis is on teaching dental hygiene (preventing caries and gingivitis) and prophylactic cleansing.

#### 9. **H**ealthful School Environment
Strict minimum standards are enforced for structural and environmental sanitation:
*   **Location & Site:** Minimum **5 acres** for primary schools and **10 acres** for middle/higher schools.
*   **Classroom Capacity:** Maximum **40 students** per classroom.
*   **Per Capita Space:** Not less than **10 sq. feet** per student.
*   **Furniture:** Use of **"Minus type"** desks to prevent postural defects.
*   **Doors & Windows:** Combined area should be **> 25% of the floor area** to ensure cross-ventilation.
*   **Sanitation:** **1 urinal per 60 students** and **1 sanitary latrine per 100 students** (separate for boys and girls).

#### 10. **E**ducation (Health Education)
*   *“Every school child is a health worker”*. 
*   Imparting practical knowledge regarding personal hygiene, environmental sanitation, family life, and road safety.

#### 11. **E**ducation of Handicapped Children
*   The goal is early assistance so the child reaches their maximum potential and becomes an independent, self-supporting member of society. 

#### 12. **H**ealth **R**ecords (Maintenance)
*   A **Cumulative Health Record** containing identifying data, past health history, physical examination findings, and services provided must be kept for every student. 
*   These records provide a continuous link between the home, school, and community.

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
