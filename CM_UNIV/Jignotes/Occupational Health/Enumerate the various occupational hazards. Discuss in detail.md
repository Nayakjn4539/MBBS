---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 512
---

# Enumerate the various occupational hazards. Discuss in detail

### **Classification of Occupational Hazards**

An industrial worker may be exposed to five major types of hazards depending upon their occupation. 

**Mnemonic to remember occupational hazards:** **_P_**lease **_C_**atch **_B_**ig **_M_**ad **_P_**enguins
(**P**hysical, **C**hemical, **B**iological, **M**echanical, **P**sychosocial)

| Hazard Category | Key Examples & Associated Diseases |
| :--- | :--- |
| **Physical Hazards** | **Heat/Cold:** Heat stroke, heat exhaustion, frostbite, trench foot.<br>**Light:** Miner's nystagmus, occupational cataract.<br>**Pressure:** Caisson disease (decompression sickness), air embolism.<br>**Noise/Vibration:** Occupational deafness, vibration white fingers.<br>**Radiation:** Leukemia, aplastic anemia, skin cancer. |
| **Chemical Hazards** | **Gases:** CO, CO2, HCN, SO2, NH3 (cause gas poisoning).<br>**Dusts (Pneumoconioses):** Silica (Silicosis), Coal (Anthracosis), Asbestos (Asbestosis), Cotton (Byssinosis), Sugarcane (Bagassosis).<br>**Metals/Chemicals:** Lead, mercury, cadmium, acids, alkalies, pesticides. |
| **Biological Hazards** | Brucellosis, leptospirosis, anthrax, tetanus, fungal infections, hydatidosis. Seen often in agricultural workers and animal product handlers. |
| **Mechanical Hazards** | Injuries, accidents caused by machinery, protruding and moving parts. |
| **Psychosocial Hazards** | Industrial neurosis, hypertension, peptic ulcer, anxiety, depression, behavioral changes (alcoholism, drug abuse) due to poor human relationships, frustration, or lack of job satisfaction. |

---

### **Prevention and Control of Occupational Diseases**

The prevention of occupational diseases is grouped under three main headings: **Medical**, **Engineering**, and **Statutory/Legislative** measures. 

> [!warning] Diagram Alert
> Flowchart classifying the Prevention of Occupational Diseases into three distinct branches: Medical Measures, Engineering Measures, and Statutory/Legislative Measures

#### **<u>1. Medical Measures</u>**
These measures form the foundation of an efficient occupational health service. 
**Mnemonic:** **_P_**eter **_P_**an **_M_**akes **_N_**o **_S_**illy **_R_**at **_H_**ats

1. **<u>P</u>re-placement Examination:** Done at the time of employment to place the *"right man in the right job"* (Ergonomics). It establishes a baseline benchmark for future comparison and ensures workers with specific conditions are not placed in hazardous roles (e.g., an asthmatic in a dye factory).
2. **<u>P</u>eriodical Examination:** Routine check-ups to detect slow-developing occupational diseases early (Secondary Prevention). Frequency depends on the hazard (e.g., daily for dichromates, monthly for lead, annually for general exposures).
3. **<u>M</u>edical and Health Care Services:** Providing first aid, immunizations, and comprehensive medical care (often through schemes like ESI).
4. **<u>N</u>otification:** Statutory notification of suspected or confirmed occupational diseases helps investigate working conditions and initiate protective measures.
5. **<u>S</u>upervision of Working Environment:** Periodic physician inspections of lighting, ventilation, noise, and humidity to advise management on occupational physiology and fatigue.
6. **<u>R</u>ecord Maintenance:** Compiling worker health and disability records to evaluate hazard risks and preventive adequacy.
7. **<u>H</u>ealth Education & Counselling:** Educating workers on risks, personal hygiene, and the correct use of protective devices before they enter the factory.

*Clinical Relevance:* Routine biological monitoring during periodical exams (e.g., assessing coproporphyrin or basophilic stippling for lead exposure) allows clinicians to intercept diseases before irreversible pathological damage occurs.

#### **<u>2. Engineering Measures</u>**
Engineering measures should ideally commence at the blue-print stage to alter the environment and stop hazards at their source.
**Mnemonic:** **_B_**uildings **_H_**ave **_V_**ents, **_M_**achines **_S_**uck **_D_**ust. **_E_**nclose, **_I_**solate, **_E_**xhaust & **_P_**rotect! 

1. **<u>B</u>uilding Design:** Appropriate floors, walls, ceilings, and cubic space must be planned initially.
2. **<u>H</u>ouse-keeping:** General cleanliness, wet sweeping of dust, and keeping protective equipment clean prevents hazard accumulation.
3. **<u>V</u>entilation (General):** Ensuring fresh air circulation (minimum 500 cu. ft. per worker) decreases airborne hazards.
4. **<u>M</u>echanization:** Replacing hand-operations with mechanical devices prevents conditions like dermatitis.
5. **<u>S</u>ubstitution:** Replacing harmful materials with harmless ones (e.g., using zinc instead of lead paints, or phosphorus sesquisulphide instead of white phosphorus).
6. **<u>D</u>ust Control:** Using water sprays (wet drilling) and adding moisture during grinding to suppress dust.
7. **<u>E</u>nclosure:** Completely enclosing hazardous machinery to trap dust and fumes.
8. **<u>I</u>solation:** Separating offensive processes in a different building, or performing them at night to minimize the number of exposed workers.
9. **Local <u>E</u>xhaust Ventilation:** Capturing dust and fumes exactly at their point of origin using suction hoods and ducts.
10. **<u>P</u>rotective Devices:** Instructing workers to use respirators, ear muffs, safety shoes, helmets, barrier creams, and goggles appropriately.
11. **Environmental & Statistical Monitoring:** Periodically sampling the factory atmosphere to ensure contaminants stay within permissible limits, and reviewing health data to evaluate safety.
12. **Research:** Studying permissible exposure limits and investigating accident prevention.

#### **<u>3. Statutory or Legislative Measures</u>**
Society enforces laws to ensure employers maintain standards for worker health, safety, and welfare. 
1. **The Factories Act, 1948:** Specifies environmental sanitation standards (e.g., disposal of wastes, minimum 500 cu. ft. space/worker), regulates working hours (max 48 hours/week), restricts employment of young children, and mandates safety officers. It also lists notifiable occupational diseases.
2. **The Employees' State Insurance (ESI) Act, 1948:** A unique social insurance scheme providing full medical care, sickness benefits, maternity benefits, disablement benefits, and dependent pensions to industrial workers and their families.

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
