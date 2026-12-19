---
status: pending
tags: []
subject: Community Medicine
topic: HEALTH PROGRAMMES IN INDIA
up: 222
---

# Village Health & Nutrition Day (VHND).

**Definition and Concept**
Village Health & Nutrition Day (VHND) is a key strategy under the [[National Health Mission\|National Health Mission (NHM)]] (formerly NRHM) to provide primary health care services at the doorstep of the community. It serves as a platform for the convergence of services provided by the Health Department and the [[ICDS Scheme|Integrated Child Development Services (ICDS)]] scheme. It is an important tool for community empowerment and participation at the grassroots level.

**Schedule and Venue**
*   **Frequency:** Organized at least **once in a month** in each village.
*   **Venue:** Usually held at the Anganwadi Centre (AWC) or other community-level facility platforms.
*   **Duration:** Each VHND should last for at least **4 hours** of contact time between the service providers and beneficiaries.

**Key Participants and Organizers**
The event is organized with the coordination of the "frontline worker trinity":
1.  **Auxiliary Nurse Midwife (ANM) / Female Health Worker**
2.  **Anganwadi Worker (AWW)**
3.  **Accredited Social Health Activist (ASHA)**

*Supervision:* Supported by Medical Officers, Lady Health Visitors (LHV), and PRI (Panchayati Raj Institution) members.

---

### Package of Services Provided at VHND

The services are primarily preventive and promotive, focusing on [[Indicators of Health\|Maternal and Child Health (MCH)]] and nutrition.

**1. Maternal Health (Antenatal & Postnatal Care)**
*   **Registration:** Early registration of pregnancies.
*   **ANC:** Comprehensive Antenatal Care (ANC) check-ups (Blood pressure, Abdominal exam, Hb estimation).
*   **Supplements:** Distribution of Iron and Folic Acid (IFA) tablets and Calcium.
*   **Counseling:** Birth preparedness, institutional delivery promotion, and danger signs identification.
*   **Post-partum care:** Check-ups for recently delivered mothers.

**2. Child Health and Immunization**
*   **Vaccination:** Administration of vaccines as per the [[National Immunization Schedule]] to all under-5 children.
*   **Vitamin A:** Administration of Vitamin A solution.
*   **Minor Ailments:** Symptomatic care for fever, diarrhea, ARI, and worm infestation.

**3. Nutrition Services**
*   **Growth Monitoring:** Weighing of children (0–6 years) to assess nutritional status.
*   **Malnutrition Management:** Identification of malnourished children by AWW; counseling and referral of severe cases.
*   **Supplements:** Mobilization for food supplementation (take-home rations) under ICDS.

**4. Family Planning**
*   **Counseling:** Information on spacing and limiting methods.
*   **Distribution:** Distribution of contraceptives like condoms and oral contraceptive pills (OCPs).

**5. Health Education and Communication**
*   **IEC/BCC:** Health communication to mothers, adolescents, and community members regarding hygiene, sanitation, and nutrition.
*   **Adolescent Health:** Outreach activities involving adolescents (e.g., menstrual hygiene, WIFS).

**6. Vital Events**
*   Registration of **Births and Deaths**.

---

### Roles and Responsibilities

| Functionary | Key Responsibilities during VHND |
| :--- | :--- |
| **[[Accredited Social Health Activist\|ASHA]]** | • **Mobilization:** Brings beneficiaries (pregnant women, children) to the center.<br>• **Counseling:** Interpersonal communication on health issues.<br>• **Update:** Helps AWW/ANM update the eligible couple and child registers. |
| **Anganwadi Worker (AWW)** | • **Organizer:** Arrangements at the AWC.<br>• **Nutrition:** Weighs children, plots growth charts, provides supplementary nutrition.<br>• **Depot Holder:** Issues drug kits to ASHA. |
| **[[Levels of Health Care\|ANM]]** | • **Service Provider:** Administers vaccines, conducts ANC check-ups.<br>• **Planning:** Prepares due lists for immunization and ANC.<br>• **Supervision:** Guides ASHA and AWW. |

---

### Clinical Relevance
*   **Risk Detection:** VHND acts as the first point of screening for **High-Risk Pregnancies** (e.g., pre-eclampsia, severe anemia) and **Severe Acute Malnutrition (SAM)** in children, ensuring timely referral.
*   **Disease Control:** It is the primary site for executing national programs like [[National Vector Borne Disease Control Program - Malaria\|National Vector Borne Disease Control Programme (NVBDCP)]] (e.g., fever mass surveys) and TB control at the village level.

### Mnemonic
**"V-H-N-D"** Services:
*   **V** - **Vaccination** (Immunization & Vitamin A)
*   **H** - **Health Check-ups** (ANC/PNC, Minor ailments)
*   **N** - **Nutrition** (Growth monitoring, IFA, Supplements)
*   **D** - **Delivery preparedness** (Family planning, Birth/Death registration)

> [!warning] Diagram Alert
> Flowchart showing the convergence of NHM and ICDS at the village level leading to VHND, with ASHA, ANM, and AWW feeding into the system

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
