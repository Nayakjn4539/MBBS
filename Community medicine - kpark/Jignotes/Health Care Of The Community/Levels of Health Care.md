---
status: pending
tags: []
subject: Community medicine - kpark
topic: Health Care Of The Community
up: 183
---

# Levels of Health Care

Health services are generally organized into three distinct levels based on the complexity of care provided and the infrastructure available. Each level is supported by a higher level to which patients are referred for more specialized management.

### 1. Primary Health Care (Primary Level)

*   **Definition:** This is the **first level of contact** between the individual/family/community and the national health system. It provides Essential Health Care.
*   **Characteristics:**
    *   It brings health care **as close as possible** to where people live and work.
    *   It is the most effective level for dealing with the majority of prevailing health problems within the context of the community's needs.
    *   It uses **appropriate technology** and methods that are scientifically sound and socially acceptable.
*   **Infrastructure/Providers in India:**
    *   Sub-centres (SCs).
    *   Primary Health Centres (PHCs).
    *   **Grass-root level workers:** [[Community medicine - kpark/Jignotes/National Health Programmes/ASHA]] (Accredited Social Health Activist), [[ICDS Scheme|Anganwadi Worker]], Village Health Guides, and Trained Dais.
    *   **Health and Wellness Centres (HWCs):** Upgraded Sub-centres and PHCs providing Comprehensive Primary Health Care.

> **Clinical Relevance:** A patient with fever, minor injuries, diarrhea, or requiring immunization/antenatal check-ups visits this level. Most health needs are resolved here.

### 2. Secondary Health Care (Intermediate Level)

*   **Definition:** This is the **intermediate level** of health care where more complex problems are dealt with.
*   **Characteristics:**
    *   It serves as the **First Referral Level** (FRU) in the health system.
    *   It provides essentially curative services and basic specialist facilities.
    *   It deals with cases referred from the Primary Level.
*   **Infrastructure/Providers in India:**
    *   Community Health Centres (CHCs).
    *   District Hospitals.
    *   **Sub-district Hospitals** (Taluk Hospitals).

> **Clinical Relevance:** A patient requiring a C-section, hernia repair, or management of severe pneumonia who cannot be managed at a PHC is referred here.

### 3. Tertiary Health Care (Central/Regional Level)

*   **Definition:** This is the **highest level** of care offering super-specialist services.
*   **Characteristics:**
    *   It requires highly specialized equipment, facilities, and expertise.
    *   It serves as the **Second Referral Level**.
    *   Besides patient care, these institutions provide **planning, managerial skills, and teaching/training** for specialized staff.
*   **Infrastructure/Providers in India:**
    *   Medical Colleges and Hospitals.
    *   Regional Hospitals.
    *   All India Institutes (e.g., AIIMS).
    *   Specialized Hospitals (e.g., Cancer Institutes).

> **Clinical Relevance:** A patient requiring cardiac bypass surgery, neurosurgery, or advanced cancer treatment is referred to this level.

> [!warning] Diagram Alert
> Pyramid showing the hierarchy of health care. Base: Primary Care (PHC/SC), Middle: Secondary Care (CHC/District Hospital), Apex: Tertiary Care (Medical Colleges/Specialized Institutes)

### Comparative Overview of Levels of Health Care

| Feature | Primary Level | Secondary Level | Tertiary Level |
| :--- | :--- | :--- | :--- |
| **Contact Point** | First level of contact | First Referral Level | Second Referral Level/Apex |
| **Complexity** | Basic/Essential care | Intermediate/Complex care | Super-specialized/Highly Complex |
| **Institutions** | Sub-centres, PHC | CHC, District Hospitals | Medical Colleges, Regional Institutes |
| **Focus** | Preventive, Promotive, Basic Curative | Curative, Basic Specialist care | Specialized Curative, Teaching, Research |
| **Coverage** | Small population (Village level) | Block/District level | Regional/National level |
| **Provider** | Health Workers (ANM, ASHA, MPW), Medical Officers | Specialists (Surgeon, Physician, Pediatrician, OBGYN) | Super-specialists, Researchers, Professors |

### The Referral System

A fundamental function of the health care system is a sound **Referral System**.
*   It ensures continuity of care.
*   It must be a **two-way exchange**:


> **Mnemonic for Levels of Care:**
> **P** = **P**eripheral (Primary - Subcenter/PHC)
> **S** = **S**pecialist (Secondary - CHC/District Hospital)
> **T** = **T**eaching/Top (Tertiary - Medical College)

### 🧠 Mnemonic to remember the Hierarchy of Facilities
To easily remember the upward flow of health facilities in India from the village level to the apex level, remember this funny phrase: 
**"<u>S</u>ome <u>P</u>igs <u>C</u>an <u>D</u>ance <u>M</u>uch <u>A</u>wesome!"**

*   **S**ome = **S**ub-centre (Primary)
*   **P**igs = **P**HC (Primary)
*   **C**an = **C**HC (Secondary)
*   **D**ance = **D**istrict Hospital (Secondary)
*   **M**uch = **M**edical College (Tertiary)
*   **A**wesome = **A**IIMS / Apex Institutes (Tertiary)

---

> [!warning] Diagram Alert
> A pyramid diagram showing the 3 tiers of healthcare. The wide base represents Primary Health Care (PHCs, Sub-centres) covering the largest population. The middle tier represents Secondary Health Care (CHCs, District Hospitals). The narrow apex represents Tertiary Health Care (Medical Colleges, Apex Institutes). Arrows should point upwards for "Referral" and downwards for "Counter-Referral" (Back-referral).

---

### 🩺 Clinical Relevance: The Two-Way Referral System
A fundamental and necessary function of any health care system is to establish a **sound referral system**. 
*   It must be a **two-way exchange** of information. 
    1.  **Referral:** Sending patients to a higher level for specialized care.
    2.  **Counter-Referral/Feedback:** Returning patients to the original centre with information for follow-up care.
*   *Upward Referral:* When a primary care doctor sends a patient with a complex complication to a district hospital or medical college.
*   *Downward Referral (Counter-Referral):* Returning the patient to the primary care provider who initially referred them, along with clear discharge summaries and instructions for follow-up care. 
*   **Why is this critical?** It ensures *continuity of care* and inspires confidence in the consumer regarding the health system. If the referral system is weak (as seen in many developing nations), tertiary hospitals become overcrowded with basic cases, while primary centers remain underutilized.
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
