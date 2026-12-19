---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 233
---

# Write a brief note on the facilities for

### Facilities for Scheduled Tribes under National Health Mission (NHM)

The National Health Mission (NHM) has established specific, relaxed guidelines and facilities to cater to the unique needs, remote habitations, and dispersed populations of Scheduled Tribes (ST) in India. 

#### 1. Relaxed Health Care Infrastructure Norms
To ensure equitable healthcare access in geographically difficult and tribal areas, the population norms for establishing healthcare centres are significantly relaxed compared to plain/general areas.

| Health Facility | Norm for General/Plain Areas | **Norm for Tribal/Hilly/Desert Areas** |
| :--- | :--- | :--- |
| **Sub-Centre (HSC)** | 1 per 5,000 population | **1 per 3,000 population** |
| **Primary Health Centre (PHC)** | 1 per 30,000 population | **1 per 20,000 population** |
| **Community Health Centre (CHC)** | 1 per 1,20,000 population | **1 per 80,000 population** |

*Note: Despite these relaxed norms, surveys indicate a persistent infrastructure shortfall in tribal areas across various states, with a 27% deficit in Sub-centres, 40% in PHCs, and 31% in CHCs against the required numbers.*

> [!warning] Diagram Alert
> Flowchart depicting the relaxed population norms for health infrastructure (Sub-centre, PHC, CHC) in tribal areas compared to general areas

#### 2. Health Human Resource (HHR) Provisions
Tribal areas face a huge gap in human resources due to social and professional isolation, limited scope for growth, and difficult working conditions. To combat this, the MoHFW and Ministry of Tribal Affairs constituted an expert committee (under Dr. Abhay Bang) in 2013, which recommended several targeted measures for tribal health:

1. **Local Tribal Providers:** The healthcare provider should ideally be a local tribal, ensuring cultural acceptability and a vibrant, accessible health workforce.
2. **Community-Centric Workforce:** The centre of gravity of the health workforce should be placed closer to the communities rather than relying solely on top-tier specialists.
3. **ASHA Workers:** 
   * *Relaxed Norms:* The general norm of 1 ASHA per 1,000 population is relaxed to **1 ASHA per habitation** in tribal, hilly, and desert areas.
   * *Expanded Role:* ASHAs in tribal areas are given an expanded role, expecting a total of 4 hours of work per day across eight functional areas.
4. **Mid-Level Care Providers:** Creation of mid-level care providers through specific bridge courses, who are then deployed directly at the sub-centres.
5. **Increased Compensation:** To attract medical officers (MOs) to work in tribal areas, recommendations include substantially increasing their total salary.
6. **Dedicated Medical Colleges:** Establishment of dedicated medical colleges exclusively for tribal students within scheduled tribal districts to build a sustainable local medical workforce.

#### 🧠 Mnemonic to remember HHR strategies for Tribal Health: **TRIBAL**
*   **T** - **T**raining local tribals as frontline health providers
*   **R** - **R**elaxed norms (1 ASHA per tribal habitation instead of 1 per 1000)
*   **I** - **I**ncreased salary and incentives for Medical Officers
*   **B** - **B**ridge courses to create mid-level care providers
*   **A** - **A**SHA's expanded role (working 4 hours/day)
*   **L** - **L**ocal dedicated medical colleges exclusively for tribal students

#### 🩺 Clinical & Public Health Relevance
Tribal populations in India face a **triple burden of disease**:
*   *Communicable Diseases:* Disproportionate burden of Malaria (contributing to 50% of total malaria mortality in India), Tuberculosis, and Leprosy.
*   *Non-Communicable & Genetic Diseases:* Rising prevalence of hypertension (affecting 1 in 4 tribal adults), and high frequencies of genetic traits like Sickle Cell Anaemia and G6PD deficiency.
*   *Mental Health & Trauma:* High prevalence of tobacco (72% in men) and alcohol consumption (50% in men), alongside increased risks of animal bites (snakes, scorpions) due to proximity to forests.
Implementing these relaxed norms and deploying culturally sensitive, local health workers is _absolutely critical_ to bridging this gap, ensuring early diagnosis, and improving treatment compliance (e.g., DOTS for TB or MDT for Leprosy) within these vulnerable populations.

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
