---
status: pending
tags: []
subject: Community medicine - kpark
topic: Communicable Diseases - Arthropod-Borne Infections
up: 64.2
Date: 2026-06-19
Time: 19:07
video link:
---
# National Vector Borne Disease Control Programme (NVBDCP): Dengue & Dengue Hemorrhagic Fever (DHF)

The **National Vector Borne Disease Control Programme (NVBDCP)** is the central nodal agency for the prevention and control of vector-borne diseases in India, operating under the overarching umbrella of the National Health Mission (NHM). While it covers multiple diseases, its approach to **Dengue and Dengue Hemorrhagic Fever (DHF)** is highly specialized due to the explosive epidemic potential and rapid urbanization contributing to the disease spread.

Here is an exam-ready overview of the program's goals, strategic steps, and achievements specifically tailored to Dengue/DHF.

---

### 🎯 Goals and Objectives

The NVBDCP aligns its targets with the **Global Strategy for Dengue Prevention and Control (2012–2020)**. Using 2010 as the baseline year, the primary goals are:

- To **reduce dengue mortality** by at least $50%$.
- To **reduce dengue morbidity** by at least $25%$.
- To estimate the true burden of the disease.

### 🛠️ Strategic Steps & Action Plan

In 2011, a comprehensive **mid-term plan** was developed and circulated to all states for the prevention and control of Dengue/DHF.

**🔥 Mnemonic to remember the 8 pillars of the Mid-Term Plan:** **S**mart **C**ommunities **V**anquish **O**utbreaks **C**ompletely **B**y **I**ntegrating **M**easures!

1. **Surveillance (Disease & Entomological):**
    - Continuous monitoring of case trends and _Aedes_ mosquito breeding indices (House Index, Container Index, Breteau Index).
2. **Case Management (Laboratory & Clinical):**
    - Alerting hospitals to make adequate arrangements for managing Dengue and DHF cases to prevent mortality.
    - Focus on symptomatic management, fluid replacement, and monitoring hematocrit and platelet counts.
3. **Vector Management:**
    - **Environmental management:** Source reduction (eliminating artificial water collections like tires, coolers, and broken pots).
    - **Chemical control:** Targeted use of larvicides and adulticides (e.g., ultra-low volume fogging during outbreaks).
    - **Personal protection:** Promoting the use of protective clothing and mosquito repellents.
    - **Legislation:** Enforcing civic bye-laws to prevent mosquitogenic conditions.
4. **Outbreak Response:**
    - Preparation of a robust **Contingency Plan** outlining the demarcation of affected areas, epidemic preparedness, containment, and media management.
5. **Capacity Building:**
    - Training of medical officers, strengthening human resources, and promoting operational research.
6. **Behavioural Change Communication (BCC):**
    - Intensive Information, Education, and Communication (IEC) activities detailing the _"Do’s and Don'ts"_ for dengue prevention.
    - **Public Awareness Days:** Observation of **National Dengue Day** on 16th May and **Anti-Dengue Month** in July.
7. **Inter-sectoral Coordination:**
    - Collaborating with non-health ministries like Urban Development, Rural Development, Panchayati Raj, Surface Transport, and Education to eliminate breeding sites.
8. **Monitoring and Supervision:**
    - Regular analysis of reports, field visits, and prompt feedback to state health authorities.

---

### 🏆 Key Achievements & Diagnostic Network

To ensure that cases are detected early and managed properly (preventing the progression from Dengue Fever to severe DHF or Dengue Shock Syndrome), the NVBDCP has established a massive laboratory network:

- **Sentinel Surveillance Hospitals (SSHs):** The government has identified and established **521 SSHs** across endemic states to augment diagnostic facilities.
- **Apex Referral Laboratories:** For advanced diagnosis and back-up support, **14 Apex Referral Labs** have been linked with the SSHs.
- **Free Diagnostic Kits:**
    - **IgM Capture ELISA test kits:** Provided free of cost through the _National Institute of Virology (NIV), Pune_, to detect cases after the 5th day of infection.
    - **NS1 ELISA kits:** Introduced under the program for early diagnosis, capable of detecting the dengue virus antigen from the **1st day** of infection.
- **Funding:** Contingency grants are actively provided to meet operational costs at these centers.

---

### 🔬 Brief Epidemiological Determinants (Contextual Basics)

- **Agent:** Dengue virus (Flavivirus), Serotypes 1, 2, 3, and 4. Co-circulation of multiple serotypes increases the risk of severe DHF.
- **Vector:** _Aedes aegypti_ and _Aedes albopictus_. _Aedes aegypti_ is a highly domesticated, day-biting mosquito that breeds in artificial clean water containers.
- **Clinical Relevance:** Uncomplicated dengue is managed with paracetamol and ORS. Progression to DHF is marked by plasma leakage (rising hematocrit $\ge 20%$ ) and severe thrombocytopenia, requiring urgent IV fluid (crystalloids/colloids) intervention to prevent Dengue Shock Syndrome (DSS).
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
