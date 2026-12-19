---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 309
---

# Discuss Integrated Child Development Scheme

### INTEGRATED CHILD DEVELOPMENT SERVICES (ICDS) SCHEME

Launched on **2nd October 1975** in pursuance of the National Policy for Children, ICDS is one of the world’s largest and most unique programmes for early childhood development. 

*   **Nodal Ministry:** Ministry of Women and Child Development (MWCD), Government of India.
*   **Heart of the ICDS System:** The *Anganwadi* (which literally means a courtyard play centre).
*   **Funding:** It is a Centrally-sponsored Scheme implemented through State Governments/UT Administrations.

---

#### 🎯 Objectives of ICDS
The scheme focuses on both preventive and developmental efforts to achieve the following:
1.  **Improve** the nutritional and health status of children in the age group of 0–6 years.
2.  **Lay the foundation** for the proper psychological, physical, and social development of the child.
3.  **Reduce** the incidence of mortality, morbidity, malnutrition, and school drop-out rates.
4.  **Achieve** effective coordination of policy and implementation among various departments to promote child development.
5.  **Enhance** the capability of the mother to look after the normal health and nutritional needs of the child through proper nutrition and health education.

---

#### 👥 Beneficiaries
The scheme is universally applicable, irrespective of the income of the family (BPL is no longer the sole criteria):
*   Children below 6 years of age (0–72 months).
*   Pregnant women.
*   Lactating (nursing) mothers.
*   Women in the reproductive age group (15–45 years).
*   Adolescent girls (11–18 years) — *Covered under the Kishori Shakti Yojana (KSY)*.

---

#### 📦 Package of Services
To achieve its objectives, ICDS provides an integrated package of **six** essential services. 

> **🧠 Mnemonic to remember the 6 ICDS Services:**
> **"<u>I</u> <u>S</u>ee <u>H</u>uge <u>R</u>ats <u>N</u>ear <u>N</u>oodles"**
> *   **<u>I</u>**mmunization
> *   **<u>S</u>**upplementary Nutrition
> *   **<u>H</u>**ealth Check-ups
> *   **<u>R</u>**eferral Services
> *   **<u>N</u>**on-formal Pre-school Education
> *   **<u>N</u>**utrition and Health Education

| Service | Target Group | Primary Service Provider |
| :--- | :--- | :--- |
| **Supplementary Nutrition** | Children < 6 yrs, Pregnant & Lactating Mothers, Adolescent girls | Anganwadi Worker (AWW) & Helper |
| **Immunization** | Children < 6 yrs, Pregnant Mothers | ANM / Medical Officer (MO) |
| **Health Check-up** | Children < 6 yrs, Pregnant & Lactating Mothers | ANM / MO / AWW |
| **Referral Services** | Children < 6 yrs, Pregnant & Lactating Mothers | AWW / ANM / MO |
| **Non-formal Pre-school Education** | Children 3–6 years of age | Anganwadi Worker (AWW) |
| **Nutrition & Health Education** | Women (15–45 years) | AWW / ANM / MO |

---

#### 🍲 Supplementary Nutrition Norms (Revised)
Supplementary feeding support is given for **300 days in a year**. The AWW attempts to bridge the caloric gap between the national recommended intake and the average intake.

| Beneficiary Category | Revised Calories (Kcal/day) | Revised Protein (g/day) |
| :--- | :--- | :--- |
| **Children (6–72 months)** | 500 | 12–15 |
| **Severely Malnourished Children (6–72 months)** | 800 | 20–25 |
| **Pregnant Women & Nursing Mothers** | 600 | 18–20 |
*(Note: For severely malnourished children, the daily supplement is effectively doubled and they receive therapeutic food/special care.)*

---

#### 🏢 Administrative Setup & Population Norms

> [!warning] Diagram Alert
> Flowchart depicting the organizational hierarchy of an ICDS project from the Block level (CDPO) down to the Village level (Anganwadi Worker)

The administrative unit for an ICDS project is the **Community Development Block** (for rural areas) or **Tribal Development Block** (for tribal areas). 
*   A rural/urban project typically covers a population of **1,00,000**.
*   A tribal project covers a population of **35,000** (due to difficult terrain).

**Hierarchical Team Structure:**
1.  **Child Development Project Officer (CDPO):** In charge of the entire ICDS block (manages ~100 Anganwadis).
2.  **Mukhya Sevika (Supervisor):** Supervises a circle of 20–25 Anganwadis and acts as a mentor and guide to the AWWs.
3.  **Anganwadi Worker (AWW) & Helper:** The focal point of delivery at the grassroots level. She is an honorary worker from the local community, trained for 4 months in health, nutrition, and child care.

**Population Norms for Setting up an Anganwadi Centre (AWC):**
*   *Rural / Urban / Plains:* 1 AWC per 400–800 population.
*   *Tribal / Hilly / Desert / Riverine:* 1 AWC per 300–800 population.
*   *Mini-AWC:* 1 per 150–400 population (150–300 in tribal/difficult areas). 

---

#### 🩺 Clinical & Public Health Relevance
*   **Growth Monitoring:** AWWs utilize WHO Child Growth Standards (2006) to maintain weight-for-age charts. Identifying children in the "Yellow" (moderate malnutrition) or "Red" (severe malnutrition) zones enables prompt clinical intervention and referral to Nutritional Rehabilitation Centers (NRCs).
*   **Child Survival:** By co-locating immunization (via ANMs) and supplementary nutrition at the AWC, ICDS actively breaks the synergistic cycle of malnutrition and infection, substantially lowering Infant Mortality Rates (IMR) and Under-5 Mortality Rates (U5MR) in the covered areas.
*   **Convergence:** ICDS acts as the central hub for other vital public health schemes like the *Poshan Abhiyaan*, *Kishori Shakti Yojana* (KSY), and *Village Health and Nutrition Days* (VHNDs).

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
