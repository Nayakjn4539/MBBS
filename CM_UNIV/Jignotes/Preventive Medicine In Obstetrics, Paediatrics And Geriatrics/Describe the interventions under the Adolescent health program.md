---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 315
---

# Describe the interventions under the Adolescent health program

### **Adolescent Health Programme Interventions**

The Adolescent Health Programme focuses on the holistic health and development of the 10–19 years age group, addressing their diverse needs across individual, family, school, and community levels. The flagship initiative driving these interventions in India is the **Rashtriya Kishor Swasthya Karyakram (RKSK)**, functioning under the overarching RMNCH+A strategy.

> [!warning] Diagram Alert
> Flowchart illustrating the 4 levels of Adolescent Health Interventions: Individual, Family, School, and Community approaches

### **Six Strategic Priorities of Adolescent Health (RKSK)**
To address the diverse needs of adolescents, the programme focuses on six core areas. 

> **Mnemonic to remember the 6 priorities:** 
> ***"M**y **I**gloo **N**eeds **N**ew **S**uper **S**ecurity"*
> * **M** = **M**ental health
> * **I** = **I**njuries & violence (including gender-based violence)
> * **N** = **N**utrition
> * **N** = **N**on-communicable diseases (NCDs)
> * **S** = **S**exual and reproductive health (SRH)
> * **S** = **S**ubstance misuse

---

### **Core Interventions Under the Programme**

#### **1. Adolescent Reproductive and Sexual Health (ARSH) / AFHCs**
The ARSH programme reorganizes existing public health systems to provide adolescent-friendly services.
*   **Adolescent Friendly Health Clinics (AFHCs):** Establish fixed-day clinics at PHCs, CHCs, and District Hospitals. These clinics provide privacy and non-judgmental care.
*   **Services Provided:** Counseling on puberty, contraception, delaying marriage and childbearing, medical termination of pregnancy (MTP), and prevention/management of RTIs and STIs.
*   **Facility-based Counseling:** Provision of dedicated ARSH and ICTC (Integrated Counseling and Testing Centre) counselors for mental health, substance abuse, sexual abuse, and pre-marital concerns.

#### **2. Weekly Iron and Folic Acid Supplementation (WIFS)**
Implemented across rural and urban areas to break the intergenerational cycle of anemia.
*   **Target Group:** Adolescent boys and girls (10–19 years) in school, and out-of-school adolescent girls.
*   **Supplementation Regime:** Supervised fixed-day administration of IFA tablets.
*   **Biannual Deworming:** Administration of Albendazole (400 mg) every 6 months to control helminthic infestations.
*   **Screening:** Identifying moderate to severe anemia cases and referring them to appropriate health facilities.

**Table: WIFS Dosage Guidelines**
| Target Group | Elemental Iron | Folic Acid | Frequency |
| :--- | :--- | :--- | :--- |
| **Adolescents (10–19 years)** | 100 mg | 500 mcg | Weekly |
| **Children (6–10 years)** | 30 mg | 250 mcg | For 100 days/year |

#### **3. Menstrual Hygiene Scheme (MHS) / "MAHIMA"**
Aimed at ensuring adolescent girls (10–19 years) have adequate knowledge and access to menstrual hygiene.
*   **Supply:** Ensuring regular availability of high-quality, subsidized sanitary napkins via ASHA workers.
*   **Education:** Community-based health education and outreach to promote menstrual health.
*   **Disposal:** Training ASHAs, nodal teachers, and girls on the safe disposal of sanitary napkins.

#### **4. Community & School-Based Outreach Activities**
*   **Peer Educator Programme ("Saathiya" Approach):** Empowers young people to act as peer educators. Regular and sustained peer education promotes healthy behaviors, encourages peer-to-peer messaging, and builds a safe space to clarify myths.
*   **Outreach Channels:** Activities are conducted in schools, colleges, teen clubs, and during Village Health and Nutrition Days (VHNDs) to reach adolescents where they naturally congregate.

#### **5. Preventive Health Check-ups (RBSK)**
The **Rashtriya Bal Swasthya Karyakram (RBSK)** covers children and adolescents up to 18 years of age.
*   **Screening for the "4 D's":** **D**efects at birth, **D**iseases, **D**eficiencies, and **D**evelopmental delays including disabilities.
*   **Implementation:** Dedicated Mobile Health Teams conduct periodic screening in government and government-aided schools.

---

### **The 7 C's of Adolescent Health Strategy**
The programmatic execution of RKSK is based on 7 critical components:

| The "7 C's" | Description |
| :--- | :--- |
| **Coverage** | Reaching all adolescents (married/unmarried, in-school/out-of-school, rural/urban). |
| **Content** | Delivering evidence-based packages for the 6 strategic priorities. |
| **Communities** | Community-based interventions including the "Saathiya" peer educator approach. |
| **Clinics** | Strengthening Adolescent Friendly Health Clinics (AFHCs). |
| **Counselling** | Dedicated ARSH counseling on mental, sexual, and nutritional health. |
| **Communication** | Behavior Change Communication (BCC) to address myths and promote healthy lifestyles. |
| **Convergence** | Multi-sectoral coordination (Health, Education, Women & Child Development). |

---

### **Clinical Relevance**
*   **Teenage Pregnancy:** Early marriages and pregnancies carry a significantly higher risk of maternal and neonatal morbidity. AFHCs provide crucial counseling on delaying the first child, birth spacing, and contraceptive choices, effectively reducing teenage pregnancy complications.
*   **Nutritional Support:** With the prevalence of anemia being extremely high in adolescent girls (often over 50%), the WIFS program acts as a critical intervention to prevent future maternal anemia and low-birth-weight babies. 
*   **STI/HIV Prevention:** Adolescents are highly vulnerable to STIs due to unsafe sexual behaviors. Early syndromic management of STIs, Red Ribbon Clubs in colleges, and HIV pre-test counseling at ICTCs play a vital public health role.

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
