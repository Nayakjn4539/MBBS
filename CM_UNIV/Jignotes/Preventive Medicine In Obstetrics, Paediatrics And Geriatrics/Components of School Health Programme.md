---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 310
---

# Components of School Health Programme

The school health service is a personal health service aimed at providing comprehensive care for the health and well-being of children throughout their school years. 

**Mnemonic to remember the 12 components:**
*Funny tip to remember:* **F**at **C**hildren **A**re **R**eally **E**njoying **M**id-day **N**utrition, **H**aving **H**ealthy **D**ental & **E**ye **R**ecords!

*   **F** - **F**irst aid and emergency care
*   **C** - **C**ommunicable disease prevention
*   **A** - **A**ppraisal of health
*   **R** - **R**emedial measures and follow-up
*   **E** - **E**nvironment (Healthful school environment)
*   **M** - **M**ental health
*   **N** - **N**utritional services
*   **H** - **H**andicapped children education
*   **H** - **H**ealth education
*   **D** - **D**ental health
*   **E** - **E**ye health
*   **R** - **R**ecords (Maintenance)

---

#### 1. Health Appraisal 
Health appraisal covers students, teachers, and other school personnel.
*   **Periodic Medical Examination:** Carried out at the time of entry and ideally once every 6 months (as per newer NRHM guidelines) or at least every 4 years. Includes physical examination, vision, hearing, and speech tests.
*   **Daily Morning Inspection:** Teachers are trained to look for unusual clues (e.g., flushed face, rashes, sore throat, stiff neck, sleepiness, or pediculosis).
*   **School Personnel Examination:** Ensures the environment the child is exposed to is safe.

#### 2. Remedial Measures and Follow-up
Medical examinations must be followed by appropriate treatment.
*   Special clinics at Primary Health Centres (PHCs) or selected dispensaries are assigned for school children.
*   Referral systems are established for specialized treatment (e.g., dental, eye, ENT).

#### 3. Prevention of Communicable Diseases
*   Well-planned immunization schedules against vaccine-preventable diseases (VPDs).
*   Records of all immunizations are maintained and accompany the child when leaving the school.

#### 4. Healthful School Environment
A sanitary environment is crucial for optimal emotional, social, and personal health. 

**Minimum Standards for School Sanitation in India**:

| Parameter | Recommended Standard |
| :--- | :--- |
| **Location & Site** | Away from noise/traffic; 5 acres (primary) to 10 acres (higher secondary) |
| **Structure** | Minimum 10-inch thick exterior walls; heat-resistant |
| **Classroom Capacity** | Maximum **40 students** per classroom |
| **Per Capita Space** | Not less than **10 sq. ft.** per student |
| **Furniture** | Single desks of **"Minus" type** (prevents postural defects) |
| **Doors & Windows** | Combined area should be **>25% of the floor space** |
| **Lighting & Colour** | Natural light from the **left side**; Inside walls painted white |
| **Water Supply** | Independent, safe, potable, and continuous |
| **Lavatories** | **1 urinal per 60 students** & **1 latrine per 100 students** (separate for boys/girls) |

#### 5. Nutritional Services
*   **Mid-Day Meal Scheme (MDMS):** Formulated to be a *supplement* and not a substitute for the home diet. It should supply at least **1/3 of the total energy requirement** and **1/2 of the daily protein requirement**. Minimum feeding days should be 250/year.
*   **Applied Nutrition Programme:** Developing school gardens for fresh produce and nutrition education.

#### 6. First-Aid and Emergency Care
*   Teachers must receive adequate training during in-service programs to provide first-aid for minor injuries, gastroenteritis, colic, or epileptic fits.
*   A fully equipped First-Aid Post must be present on the premises.

#### 7. Mental Health
*   Aims to shape behaviour and prevent juvenile delinquency, maladjustment, and drug addiction.
*   Vocational counsellors and psychologists help guide children into suitable careers.

#### 8. Dental Health
*   Frequent screening for dental caries and periodontal diseases at least once a year.
*   Prophylactic cleansing by dental hygienists and oral hygiene education.

#### 9. Eye Health Services
*   **School Eye Screening (SES) Programme:** Focuses on middle schools (10–14 years). Trained teachers screen students (1 teacher/150 students).
*   **Referral Cut-off:** Visual acuity **< 6/9** in either eye.
*   Includes Vitamin A administration and treatment for squint, amblyopia, and trachoma.

#### 10. Health Education
*   Considered the most important element. It aims to bring desirable changes in health knowledge, attitude, and practice.
*   Covers personal hygiene, environmental health, and family life education. 
*   *Key Concept:* "Every school child is a health worker".

#### 11. Education of Handicapped Children
*   Early intervention and mainstreaming of physically or mentally handicapped children to help them reach their maximum potential and become self-supporting members of society.

#### 12. School Health Records
*   Cumulative electronic or physical health records containing identifying data, past health history, immunization status, and screening findings. 
*   Provides a useful link between the home, school, and community.

---

### Recent Updates (Ayushman Bharat School Health Programme)
*   **Health and Wellness Ambassadors:** Two teachers (preferably one male, one female) are designated to transact health promotion and disease prevention info for one hour every week.
*   **Health and Wellness Messengers:** Students acting as agents of change in society.
*   **RBSK Integration:** Under *Rashtriya Bal Swasthya Karyakram*, screening and referral records of school children are digitized (Electronic Health Records) addressing the **4 'D's** (Defects at birth, Deficiencies, Diseases, Developmental delays).

> [!warning] Diagram Alert
> Flowchart showing the triage and referral system of School Health Screening (from Teacher/Daily Inspection -> Medical Officer Diagnosis -> Special Clinics/Tertiary Care)

**Clinical Relevance:** 
*   **Minus-type desks:** Essential for maintaining ergonomics; the edge of the desk overlaps the front edge of the seat, preventing spinal deformities (kyphosis/scoliosis) during growing years.
*   **MDMS execution:** Directly impacts scholastic performance by eliminating classroom hunger and bridging the specific gap of protein-energy malnutrition (PEM).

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
