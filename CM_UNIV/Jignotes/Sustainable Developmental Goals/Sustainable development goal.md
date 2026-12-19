---
status: pending
tags: []
subject: Community medicine
topic: Sustainable Developmental Goals
up: 435
---

# Sustainable development goal

### **Sustainable Development Goals (SDGs)**

**Definition of Sustainable Development:**
It is defined as *"development that meets the needs of the present without compromising the ability of future generations to meet their own needs"*.

**Key Historical Milestones:**
*   **Adopted by:** United Nations General Assembly on 25th September 2015 as the "Post-2015 Development Agenda" (Transforming our world: the 2030 agenda for sustainable development).
*   **Came into force:** 1st January 2016.
*   **Target year:** 2030.
*   **Successor to:** Millennium Development Goals (MDGs) which expired in December 2015.
*   **Total Scope:** Comprises **17 Goals** and **169 Targets**.

**The 5 P’s of the 2030 Agenda:**
The agenda integrates the three dimensions of sustainable development (economic, social, and environmental) around five themes:
1.  **P**eople
2.  **P**lanet
3.  **P**rosperity
4.  **P**eace
5.  **P**artnership
*Overarching Theme:* _"Leaving no one behind"_.

> [!warning] Diagram Alert
> A flowchart showing the transition from MDGs (2000-2015) to SDGs (2016-2030) highlighting the 3 pillars of sustainable development (Economic, Social, and Environmental) revolving around the 5 P's (People, Planet, Prosperity, Peace, Partnership)

---

### **SDG Goal 3: The Health Goal**
Health is centrally positioned in the 2030 Agenda. 
**Goal 3 Statement:** *"Ensure healthy lives and promote well-being for all at all ages"*.

Goal 3 includes **13 targets** (9 core targets + 4 means-of-implementation targets).

#### **The 9 Core Targets of SDG 3 (To be achieved by 2030)**

| Target | Description | Specific Metrics |
| :--- | :--- | :--- |
| **3.1** | Reduce maternal mortality | Global MMR < 70 per 100,000 live births. |
| **3.2** | End preventable newborn & child deaths | NMR at least as low as 12/1000 live births; U5MR at least as low as 25/1000 live births. |
| **3.3** | End epidemics of communicable diseases | End AIDS, Tuberculosis, Malaria, and Neglected Tropical Diseases (NTDs); combat hepatitis and water-borne diseases. |
| **3.4** | Reduce Non-Communicable Diseases (NCDs) | Reduce premature mortality from NCDs by 1/3rd (via prevention/treatment); promote mental health. |
| **3.5** | Combat substance abuse | Strengthen prevention and treatment of substance abuse, including narcotics and harmful use of alcohol. |
| **3.6** | Reduce road traffic accidents | Halve global deaths and injuries from road traffic accidents by **2020**. |
| **3.7** | Sexual & reproductive health | Ensure universal access to sexual and reproductive health-care services, including family planning. |
| **3.8** | Universal Health Coverage (UHC) | Achieve UHC, financial risk protection, and access to quality essential health-care services, medicines, and vaccines. |
| **3.9** | Reduce environmental pollution | Substantially reduce deaths and illnesses from hazardous chemicals, air, water, and soil pollution. |

> 💡 **MNEMONIC to remember the 9 Core Health Targets:**
> **"M**y **N**ew **C**at **N**ever **S**leeps **R**ight, **S**o **U**ncle **P**anics."
> *   **M**y: **M**aternal mortality (3.1)
> *   **N**ew: **N**eonatal & Under-5 mortality (3.2)
> *   **C**at: **C**ommunicable diseases (3.3)
> *   **N**ever: **N**on-communicable diseases (3.4)
> *   **S**leeps: **S**ubstance abuse (3.5)
> *   **R**ight: **R**oad traffic accidents (3.6)
> *   **S**o: **S**exual & reproductive health (3.7)
> *   **U**ncle: **U**niversal Health Coverage (UHC) (3.8)
> *   **P**anics: **P**ollution & hazardous chemicals (3.9)

#### **The 4 "Means of Implementation" Targets for SDG 3**

> 💡 **MNEMONIC to remember 3.a to 3.d:**
> **"T. R. I. P."**
> *   **T** - **T**obacco: Strengthen implementation of the WHO Framework Convention on Tobacco Control (3.a).
> *   **R** - **R**esearch: Support R&D of vaccines/medicines for diseases affecting developing countries, and provide affordable access (TRIPS agreement) (3.b).
> *   **I** - **I**nvestment: Substantially increase health financing, recruitment, development, training, and retention of the health workforce (3.c).
> *   **P** - **P**reparedness: Strengthen capacity for early warning, risk reduction, and management of national and global health risks (3.d).

---

### **Health-Related Goals Beyond SDG 3**
Health is heavily influenced by social, economic, and environmental determinants. Six other goals directly address health disparities:
*   **Goal 1:** End poverty in all its forms everywhere.
*   **Goal 2:** End hunger, achieve food security, and improved nutrition (directly impacts stunting/wasting).
*   **Goal 4:** Ensure inclusive and equitable quality education.
*   **Goal 5:** Achieve gender equality and empower all women and girls (impacts reproductive rights and violence).
*   **Goal 6:** Ensure availability and sustainable management of water and sanitation for all (combats water-borne diseases).

---

### **🩺 Clinical & Public Health Relevance**

*   **Universal Health Coverage (UHC):** Target 3.8 is the _only target that cuts across all other targets_ of the health goal. UHC provides the overarching framework for implementing a broad agenda in all countries to ensure health systems are resilient and accessible without financial hardship.
*   **Impact of COVID-19:** The pandemic caused an unprecedented health, economic, and social crisis. It severely threatened the achievement of SDGs by overwhelming health systems, pushing millions into extreme poverty, disrupting childhood immunizations, and stalling the care for NCDs, TB, Malaria, and HIV.
*   **Indian Context & Adaptation:** 
    *   India has aligned its national policies with the SDGs under the guiding principle of _"Sabka Saath, Sabka Vikas"_ ("together with all, development for all"). 
    *   The **NITI Aayog** serves as the premier think-tank monitoring India's progress toward these goals and calculating the state-wise Health Index.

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
