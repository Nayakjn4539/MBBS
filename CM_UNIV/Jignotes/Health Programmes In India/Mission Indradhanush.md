---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 243
---

# Mission Indradhanush

**Mission Indradhanush** is a massive health initiative launched by the Ministry of Health and Family Welfare, Government of India, to strengthen and re-energize the Universal Immunization Programme (UIP) and achieve full immunization coverage for all children and pregnant women at a rapid pace. 

#### **Key Highlights at a Glance**

| Feature | Details |
| :--- | :--- |
| **Launch Date** | **25th December 2014** |
| **Name Significance** | Depicts the *seven colors of the rainbow*, representing the 7 initially targeted vaccine-preventable diseases |
| **Primary Objective** | To fully immunize **>90%** of children who are either unvaccinated or partially vaccinated |
| **Target Deadline** | Originally set for 2020, but later *pre-poned to 2018* |
| **Target Beneficiaries** | Children up to 2 years of age and pregnant women who missed routine immunization |

---

#### **Diseases Covered Under the Mission**

Initially, the mission aimed to provide protection against **7 life-threatening Vaccine-Preventable Diseases (VPDs)**:
1. **D**iphtheria
2. **P**ertussis (Whooping cough)
3. **T**etanus
4. Childhood **T**uberculosis
5. **P**oliomyelitis
6. **H**epatitis B
7. **M**easles

> **Mnemonic to remember the 7 initial VPDs:**
> *"<u>**DPT**</u> **H**elps **P**revent **T**errible **M**easles!"*
> (**D**iphtheria, **P**ertussis, **T**etanus, **H**epatitis B, **P**olio, **T**uberculosis, **M**easles)

*Newer Additions:* 
Over time, the umbrella of Mission Indradhanush was expanded to include vaccinations against **Japanese Encephalitis (JE)**, **Haemophilus influenzae type B (Hib)** (as part of Pentavalent), **Rotavirus**, **Measles-Rubella (MR)**, and **Inactivated Polio Vaccine (IPV)** in selected endemic districts and states.

---

#### **Core Strategies and Implementation**

*   **Catch-Up Campaign Mode**: The mission operates as a focused and systematic "catch-up" immunization drive to cover all children who have been left out or missed out.
*   **Special Vaccination Drives**: Four special vaccination campaigns were conducted between January and June 2015 with intensive planning and monitoring.
*   **Phased Rollout**: 
    *   *Phase 1* covered **201** high-focus districts.
    *   *Phase 2* covered **297** districts.
*   **Learning from Polio Eradication**: The micro-planning, implementation, and rigorous monitoring strategies used successfully during the Polio eradication program were actively applied here.

> [!warning] Diagram Alert
> Flowchart depicting the micro-planning strategy of Mission Indradhanush from the identification of drop-out/left-out children via head-count surveys to the execution of targeted vaccination sessions

---

#### **Intensified Mission Indradhanush (IMI)**

To further accelerate the progress and reach the unreached, **Intensified Mission Indradhanush (IMI)** was launched in **October 2017**.

*   **Focus Areas**: It heavily targeted urban slums, migratory populations, nomadic sites (brick kilns, construction sites), and districts with the slowest progress.
*   **Coverage**: 190 districts/urban areas across 24 states were identified for IMI. 
*   **Target**: To achieve >90% immunization coverage by **December 2018**.
*   **Operational Tactics**: The immunization drive was spread over **7 working days** starting from the 7th of every month, specifically targeting unserved/low coverage pockets with vaccine hesitancy or vacant sub-centres.

**Recent Updates:**
*   **IMI 5.0 (August 2023)**: The latest iteration focused prominently on a massive measles vaccine campaign to achieve **100% saturation for the MR (Measles-Rubella) vaccine**.

---

#### **Clinical & Public Health Relevance**

*   **Herd Immunity**: By bridging the immunization gap and reaching >90% full immunization coverage, the mission drastically boosts *herd immunity*, breaking the chain of transmission for highly contagious diseases like measles and pertussis. 
*   **Mortality Reduction**: Catch-up immunization of left-out children directly reduces the Under-5 Mortality Rate (U5MR) and Infant Mortality Rate (IMR), aligning with India's Sustainable Development Goals (SDGs).
*   **Prevention of Epidemics**: Prompt vaccination in vulnerable settlements (like urban slums and migrant camps) prevents sudden local outbreaks of VPDs like Diphtheria and Vaccine-Derived Polioviruses (VDPV).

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
