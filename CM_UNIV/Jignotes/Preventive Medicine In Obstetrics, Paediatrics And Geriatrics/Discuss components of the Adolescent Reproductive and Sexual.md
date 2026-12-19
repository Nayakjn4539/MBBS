---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 307
---

# Discuss components of the Adolescent Reproductive and Sexual

### Adolescent Reproductive and Sexual Health (ARSH) Program

The **Adolescent Reproductive and Sexual Health (ARSH)** program is a core component of the RMNCH+A strategy focusing on reorganizing the existing public health system to meet the unique service needs of adolescents (10–19 years). The program provides a core package of promotive, preventive, curative, and counseling services for all adolescents—both married and unmarried, girls and boys. 

Under the newer guidelines, ARSH clinics have been re-branded and integrated as **Adolescent Friendly Health Clinics (AFHCs)** under the Rashtriya Kishor Swasthya Karyakram (RKSK).

---

### Core Programmatic Components

The ARSH program ensures service availability during routine sub-centre clinics and on fixed days and timings at the PHC, CHC, and District Hospital levels. It creates an enabling environment through a spectrum of four major programmatic approaches:

#### 1. Facility-Based Health Services (Adolescent Friendly Health Clinics - AFHC)
Routine clinical check-ups and treatments are provided at primary, secondary, and tertiary levels of care through designated fixed-day clinics. 
*   **Contraceptive Provision:** Distribution of condoms, OCPs, and emergency contraceptives.
*   **Menstrual Health:** Management of menstrual problems and provision of sanitary pads to improve menstrual hygiene.
*   **Infection Control:** Diagnosis and syndromic management of RTIs (Reproductive Tract Infections) and STIs (Sexually Transmitted Infections).
*   **Maternal Care:** Antenatal care (ANC) for teenage pregnancies.
*   **Nutrition:** Management of anemia through the Weekly Iron and Folic Acid Supplementation (WIFS).

#### 2. Facility-Based Counseling Services
A dedicated cadre of ARSH and ICTC (Integrated Counseling and Testing Centre) counselors provide comprehensive sexual and reproductive health counseling. 
*   **Key Topics Addressed:** Puberty, nutrition, delaying marriage and childbearing, RTI/STI prevention, contraception, and pre-marital concerns.
*   **Psychosocial Support:** Interventions for substance misuse, sexual abuse, and mental health problems.

#### 3. Community-Based Interventions (Outreach Activities)
Outreach activities provide adequate and appropriate information in spaces where adolescents normally congregate.
*   **Locations:** Schools, colleges, teen clubs, vocational training centers, and health melas.
*   **Community Integration:** Sessions are actively conducted during Village Health Nutrition Days (VHND) and in collaboration with local self-help groups.

#### 4. Capacity Building for Service Providers
Rigorous training programs for Medical Officers, ANMs, and counselors to ensure privacy, confidentiality, and a non-judgmental attitude, making the health system "Adolescent Friendly".

---

### Summary of ARSH Services

| Component | Key Services & Activities | Delivery Point |
| :--- | :--- | :--- |
| **Clinical Services** | RTI/STI treatment, contraception, ANC, menstrual disorders | AFHCs (PHC, CHC, District Hospital) |
| **Counseling** | Puberty education, substance abuse, mental health, pre-marital advice | Dedicated ARSH & ICTC Counselors |
| **Outreach** | Teen clubs, peer education, awareness campaigns | Schools, VHNDs, Vocational Centres |
| **Nutrition** | WIFS (Weekly Iron Folic Acid), anemia screening | Schools, Anganwadi Centres |

---

### Mnemonic to Remember ARSH Components

**Mnemonic:** ***"CRAZY ADOLESCENTS REQUIRE EMPATHY"***
*   **C** - **C**linics (Adolescent Friendly Health Clinics for medical services)
*   **A** - **A**wareness & Outreach (Community interventions at schools/VHNDs)
*   **R** - **R**esource Capacity Building (Training service providers)
*   **E** - **E**xpert Counseling (Dedicated ARSH & ICTC counseling)

---

> [!warning] Diagram Alert
> Flowchart demonstrating the multi-level delivery of the ARSH Program from the Community (Schools/VHNDs) to Sub-centers, and upwards to AFHCs located at PHCs, CHCs, and District Hospitals, highlighting the referral linkage.

---

### Clinical Relevance
When dealing with an adolescent patient in a clinical setting (e.g., a 15-year-old presenting with dysmenorrhea or requesting contraceptives), the physician must employ the principles of the ARSH program: **Privacy, Confidentiality, and Non-judgmental care**. Treating the immediate clinical symptom must be routinely paired with opportunistic screening for anemia (checking pallor/Hb for WIFS enrollment), assessing mental health or substance abuse, and educating the teenager on safe sexual practices and menstrual hygiene.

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
