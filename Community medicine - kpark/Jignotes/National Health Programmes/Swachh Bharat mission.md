---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 100.21
---
# Swachh Bharat Mission (SBM)

### **Basic Overview**
*   **Launch Date:** 2nd October 2014.
*   **Launched By:** Prime Minister of India at Rajghat, New Delhi.
*   **Primary Aim:** To eradicate open defecation (ODF) by 2019 by constructing 12 million toilets in rural India. 
*   **Core Structure:** The mission is divided into two distinct sub-missions:
    1.  **Swachh Bharat Mission Gramin (SBM-G)** 
    2.  **Swachh Bharat Mission Urban (SBM-U)**

> [!warning] Diagram Alert
> A flowchart showing Swachh Bharat Mission branching into SBM-Urban and SBM-Gramin, further branching into their respective key components like Household Toilets, Community Toilets, and Waste Management

---

### **1. Swachh Bharat Mission Gramin (SBM-G)**
SBM-G focuses on making Gram Panchayats free of open defecation, clean, and sanitized through solid and liquid waste management.

#### **Key Objectives**
*   Bring about an improvement in the general quality of life in rural areas by promoting cleanliness and hygiene.
*   Accelerate sanitation coverage to achieve the Swachh Bharat vision.
*   Motivate communities and Panchayati Raj Institutions (PRIs) to adopt sustainable sanitation practices.
*   Encourage cost-effective, appropriate technologies for ecologically safe sanitation.
*   Develop community-managed scientific solid and liquid waste management systems.

#### **Key Components & Beneficiaries**
*   **Household Toilets:** Incentives for construction are provided to Below Poverty Line (BPL) households and restricted Above Poverty Line (APL) households (e.g., SCs/STs, marginal farmers, landless labourers, physically handicapped, and women-headed families). A complete toilet must have a sanitary substructure, a superstructure, water facility, and a hand-washing unit.
*   **Community Sanitary Complexes:** Built for groups/settlements.
*   **Institutional Toilets:** Construction of toilets in Government schools (by Ministry of Human Resource Development) and Anganwadi centres (by Ministry of Women and Child Development) with a special focus on separate toilets for boys and girls.

---

### **2. Swachh Bharat Mission Urban (SBM-U)**
SBM-U is implemented by the **Ministry of Urban Development**. It caters to all statutory towns.

#### **Objectives**
> **Mnemonic to remember SBM-U Objectives:** **"CAMP BOSS"** 
> *(Imagine a strict **CAMP BOSS** making sure the entire urban camp is clean!)*
> *   **C** - **C**apacity augmentation for Urban Local Bodies (ULBs).
> *   **A** - **A**wareness generation about sanitation and its link to public health.
> *   **M** - **M**anual scavenging eradication.
> *   **P** - **P**rivate sector participation in capital and operational expenditure (Capex/Opex).
> *   **B** - **B**ehavioural change regarding healthy sanitation practices.
> *   **O** - **O**pen defecation elimination.
> *   **S** - **S**cientific Municipal **S**olid Waste Management.

#### **Key Components**
*   **Household Toilets:** Focuses on converting insanitary and single-pit latrines into pour-flush latrines. Targets 80% of urban households engaging in open defecation.
*   **Community Toilets:** Shared facilities primarily for low-income/informal settlements and slums where space is a constraint.
*   **Public Toilets:** Facilities for the floating population in places like markets, train stations, and tourist spots.
*   **Solid Waste Management (SWM):** Segregation at source, primary collection, transportation, resource recovery, and final disposal.

#### **Special Focus Groups under SBM-U**
*   **Manual Scavengers:** Identification, upgrading their insanitary toilets, and adequate rehabilitation.
*   **Rag Pickers:** Integration of informal sector waste workers into the formal SWM system to upgrade their working conditions.
*   **Migrants & Homeless:** Provision of adequate toilets in temporary accommodations.
*   **Construction Labourers:** Mandating access to temporary toilets at construction sites.
*   **Vulnerable Sections:** Pro-active priority for pensioners, girl children, and pregnant/lactating mothers.

---

### **Comparison Table: SBM-Gramin vs. SBM-Urban**

| Feature | SBM-Gramin (SBM-G) | SBM-Urban (SBM-U) |
| :--- | :--- | :--- |
| **Target Area** | Rural villages, Gram Panchayats | All statutory towns, Urban slums |
| **Waste Focus** | Solid & Liquid Waste Management | Municipal Solid Waste Management |
| **Toilet Types** | Individual Household Toilets, Community Sanitary Complexes, School/Anganwadi Toilets | Household Toilets, Community Toilets, Public Toilets (for floating populations) |
| **Incentives** | BPL and specific APL groups (SC/ST, women-headed) | Targeted at households with insanitary latrines or lacking space |

---

### **Clinical Relevance in Community Medicine**
The Swachh Bharat Mission plays a direct role in creating a **[[Sanitation Barrier]]**. Improper disposal of human excreta is the main focus of infection for faecal-oral diseases.
*   **Disease Prevention:** SBM directly interrupts the transmission cycle of deadly diseases like Cholera, Typhoid fever, Dysenteries, Diarrhoeas, Viral Hepatitis, Hookworm, and Ascariasis.
*   **The 6 F's Mechanism:** Sanitary latrines block the disease agent from reaching a new host via **F**aeces, **F**luids (Water), **F**ingers, **F**lies, **F**omites, and **F**ood.

> [!warning] Diagram Alert
> Sanitation Barrier illustration showing human excreta on one side, a brick wall labelled "Sanitary Latrine & SBM" in the middle, and the 6 F's (Fluids, Fingers, Flies, Fomites, Food) being blocked from reaching a healthy human host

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
