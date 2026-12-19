---
status: pending
tags: []
subject: Community medicine - kpark
topic: National Health Programmes
up: 98.1
Date: 2026-06-19
Time: 20:38
video link:
---
# National Urban Health Mission (NUHM)

The **National Urban Health Mission (NUHM)** is a sub-mission under the overarching umbrella of the National Health Mission (NHM), officially approved and launched in 2013. It was conceptualized to address the deteriorating healthcare needs of the rapidly growing urban population, with a deliberate and strategic focus on the urban poor and vulnerable sections.

### 1. Coverage and Scope

- **Target Cities:** The program covers all State capitals, district headquarters, and other cities/towns with a population of **$\ge 50,000$** (as per the 2011 census).
- **Smaller Towns:** Cities and towns with a population of $< 50,000$ are implicitly covered by the National Rural Health Mission (NRHM).
- **Metropolitan Cities:** Seven mega-cities (Mumbai, New Delhi, Chennai, Kolkata, Hyderabad, Bengaluru, and Ahmedabad) manage NUHM directly through their respective Municipal Corporations.

### 2. Target Beneficiaries

The mission pivots on populations residing in listed and unlisted urban slums.

- **Vulnerable Populations:** Homeless, street children, rag-pickers, rickshaw pullers, construction workers, brick and lime-kiln workers, sex workers, and temporary migrants.

> **Mnemonic:** To remember the highly vulnerable urban populations targeted by NUHM, think of the phrase: **"CRAZY S-H-R-I-M-P"**
> 
> - **C**onstruction workers
> - **R**ag-pickers
> - **S**treet children
> - **H**omeless
> - **R**ickshaw pullers
> - **I**ndustrial (brick & lime-kiln workers)
> - **M**igrants (temporary)
> - **P**rostitutes (sex workers)

### 3. Urban Health Care Infrastructure

NUHM establishes a structured tier system adapted specifically for the unique spatial and social dynamics of an urban setting.

#### A. Urban Primary Health Centre (U-PHC)

- **Population Norm:** 1 per 50,000 population.
- **Location:** Preferably within or near a slum (within a half-kilometer radius). For isolated slum clusters, a U-PHC can be established for a much smaller population base of 5,000–10,000.
- **Services Provided:** Routine OPD (consultation), basic lab diagnosis, drug and contraceptive dispensing, Maternal and Child Health (MCH) services, and health counseling. **It does _not_ include in-patient care.**
- **Timings:** To ensure access for daily wage earners who cannot skip work, U-PHCs often operate from **12 noon to 8 PM**.
- **Staffing:** Comprises 1 Medical Officer (In-charge), 1 part-time MO, 3 Staff Nurses, 1 LHV, 1 Pharmacist, 3–5 ANMs, 1 Public Health Manager, and support staff.

#### B. Urban Community Health Centre (U-CHC)

- **Population Norm:** 1 per 2,50,000 population (For Metro cities: 1 per 5,00,000 population).
- **Role:** Acts as a satellite hospital and First Referral Unit (FRU) for every 4–5 U-PHCs.
- **Capacity:** 30–50 bedded facility (100 beds in metros).
- **Services Provided:** Provides in-patient services, specialist medical care, minor surgical facilities, and institutional deliveries.

#### C. Sub-Centres _(Explicitly Absent in NUHM)_

- Unlike the rural health system (NRHM), **Sub-centres are NOT established under NUHM.**
- Instead, community outreach services are delivered directly through Female Health Workers (FHWs) or Auxiliary Nurse Midwives (ANMs) who are headquartered at the U-PHC. They report to the U-PHC and then move into their designated urban pockets for outreach sessions.

### 4. Community Participation and Institutions

Community involvement is a cornerstone of NUHM. To empower urban slums, localized health volunteers and committees are formed:

- **USHA (Urban Social Health Activist):**
    - **Norm:** 1 per 1000–2500 urban poor population (covers 200–500 households).
    - **Role:** Mobilizes the community, facilitates access to U-PHCs, escorts pregnant women for institutional delivery, and acts as a depot holder for ORS, IFA, oral pills, and condoms.
    - **Incentives:** Earns performance-based incentives drawn from a revolving fund kept at the U-PHC level.
- **Mahila Arogya Samiti (MAS):**
    - **Norm:** Formed per 50–100 households (250–500 population).
    - **Role:** Acts as a community-based institution taking local collective action on health, water, and sanitation.
    - **Funding:** Receives an annual untied grant of Rs. 5000.
- **Rogi Kalyan Samitis (RKS):** Created at both U-PHC and U-CHC levels for decentralized facility management and quality improvement.

### 5. Summary Table: NUHM Health Infrastructure

|Level of Care|Facility / Volunteer|Population Norm|Key Operational Features|
|---|---|---|---|
|**Community**|USHA|1,000 – 2,500|Link worker, depot holder for basic supplies|
|**Community**|Mahila Arogya Samiti|250 – 500|50-100 households, receives Rs 5000 annual grant|
|**Primary**|U-PHC|50,000|OPD services only, open 12 PM - 8 PM, No Sub-centres|
|**Secondary**|U-CHC|2,50,000|30-50 beds (100 in metros), In-patient & delivery services|

### 6. Expected Outcomes and Goals (Impact-Level Targets)

The mission has strictly defined epidemiological targets to monitor its success:

1. **Infant Mortality Rate (IMR):** Reduce IMR in urban areas by $40%$ (Target: down to 20 per 1000 live births).
2. **Maternal Mortality Ratio (MMR):** Reduce MMR in urban areas by $50%$ (Target: 1 per 1000 live births).
3. **Universal Access:** Achieve universal access to reproductive health, including reaching **$100%$ institutional deliveries**.
4. **Total Fertility Rate (TFR):** Achieve replacement level fertility, which is defined as: $$TFR = 2.1$$
5. **Disease Control:** Achieve all targets of existing National Disease Control Programmes (like NTEP, NVBDCP, etc.) in the urban landscape.

### 7. Referral Linkages and Public-Private Partnerships (PPP)

NUHM heavily relies on empaneling and accrediting existing hospitals (Urban Local Body maternity homes, state hospitals, medical colleges, and private hospitals/NGOs). These act as robust referral points for trauma care, specialized surgeries, high-risk pregnancies, mental health, and critical illnesses, ensuring a continuous and uninterrupted chain of care from the slum to the superspecialty center.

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
