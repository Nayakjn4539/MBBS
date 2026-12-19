---
status: pending
tags: []
subject: Community medicine
topic: Health Care Of The Community
up: 359
---

# Explain the role of health care worker in

### Role of Health Care Worker (Male) in Primary Care & Monitoring

The Health Worker Male, also known as the Multipurpose Worker Male – MPW(M), is a crucial frontline pillar of the primary health care delivery system. Operating at the sub-centre level (covering a population of 5,000 in plains and 3,000 in hilly/tribal areas), he shares responsibilities with the Health Worker Female (ANM) and focuses extensively on disease surveillance, environmental sanitation, and male family planning. 

Here is an easy-to-remember mnemonic to recall the core responsibilities of the Health Worker (Male): 
**💡 Mnemonic: MISTER VN**
*   **M** – **M**alaria & Vector-Borne Diseases
*   **I** – **I**mmunization & Blindness Control
*   **S** – **S**anitation (Environmental)
*   **T** – **T**uberculosis & Leprosy
*   **E** – **E**pidemics & Communicable Diseases
*   **R** – **R**eproductive & Child Health (Family Planning)
*   **V** – **V**ital Events
*   **N** – **N**utrition

---

#### 1. National Vector Borne Disease Control Programme (NVBDCP)
The MPW(M) plays an indispensable role in active and passive surveillance of vector-borne diseases:
*   **Malaria:** 
    *   Collects thick and thin blood smears from patients presenting with fever or a history of fever. 
    *   Dispatches blood smears twice a week to the PHC laboratory.
    *   Supplies Rapid Diagnostic Kits (RDKs) and replenishes anti-malarial drugs to ASHAs and Fever Treatment Depots (FTDs).
    *   Administers **radical treatment** to positive cases per the Medical Officer's protocol and monitors for toxic manifestations (e.g., from Primaquine). 
    *   Assists in supervising indoor residual spraying (IRS) operations.
*   **Kala-Azar (in endemic areas):** Enquires about cases of fever lasting >15 days, guides suspected patients to the PHC/CHC, and ensures complete treatment.
*   **Japanese Encephalitis:** Identifies fever cases with encephalitis symptoms and refers them promptly.
*   **Lymphatic Filariasis:** Identifies cases of lymphoedema, elephantiasis, and hydrocele. Trains patients in home-based foot care and coordinates Mass Drug Administration (MDA) of DEC + Albendazole.

#### 2. Tuberculosis and Leprosy (NTEP & NLEP)
*   **Tuberculosis:** Identifies individuals (especially $\ge$ 15 years) with prolonged cough or hemoptysis, collects sputum smears, and motivates patients/defaulters to ensure regular DOTS treatment. 
*   **Leprosy:** Actively searches for skin patches with loss of sensation, refers suspected cases to the MO PHC, and monitors regular intake of Multi-Drug Therapy (MDT).

#### 3. Family Planning & RCH (Reproductive and Child Health)
*   Utilizes the *eligible couple and child register* to spread awareness of small family norms.
*   **Contraceptive Distribution:** Acts as a depot holder for conventional contraceptives (condoms) and oral pills.
*   **Surgical Methods:** Helps prospective acceptors obtain sterilization services, conducts follow-up for male family planning acceptors (vasectomy/NSV), and builds rapport with satisfied acceptors to promote the programme.
*   Educates the community on the availability of Medical Termination of Pregnancy (MTP) services.

#### 4. Environmental Sanitation
*   **Water Chlorination:** Chlorinates public water sources and wells at regular intervals.
*   **Community Education:** Educates the community on proper disposal of liquid and solid wastes, construction and use of sanitary latrines, home sanitation, and the use of smokeless *chulhas*. 

#### 5. Communicable Diseases (Epidemic Surveillance)
*   Stays alert for sudden outbreaks (diarrhoea, dysentery, fever with rash, jaundice, diphtheria, tetanus, acute eye infections) and immediately notifies the MO PHC. 
*   Provides **Oral Rehydration Solution (ORS)** to diarrhoea/vomiting cases.
*   Provides counseling regarding HIV and Sexually Transmitted Diseases (STDs). 

#### 6. Immunization & Blindness Control
*   Administers vaccines (DPT, OPV, Measles, BCG) to infants and children, and Tetanus Toxoid (TT) to pregnant women, working closely with the Female Health Worker.
*   Assists the Health Assistant (Male) in executing school immunization programmes.
*   Identifies cases of visual impairment/cataracts and refers them to the MO PHC.

#### 7. Nutrition & Vital Events
*   **Nutrition:** Identifies low birth weight and malnourished infants/children (0-5 years), provides advice, and refers serious cases to the Anganwadi centre or PHC.
*   **Vital Events:** Records local births and deaths and creates community awareness regarding the legal and health importance of vital registration.

---

### Record Keeping and Monitoring

Continuous monitoring and immaculate record-keeping form the backbone of the MPW(M)'s administrative duties. 

| Function / Activity | MPW(M) Record Keeping & Monitoring Roles |
| :--- | :--- |
| **Mapping** | Surveys facilities and prepares/maintains village maps and charts. |
| **Registers** | Assists the ANM in updating the *Eligible Couple Register* and *MCH Register*. |
| **Malaria Surveillance** | Maintains a passive surveillance register recording: Number of fever cases, blood slides prepared, confirmed positive cases, and radical treatments administered. |
| **Treatment Logs** | Maintains detailed tracking records of all patients actively undergoing treatment for Tuberculosis and Leprosy. |
| **Reporting** | Prepares and submits prescribed monthly monitoring reports punctually to the Health Supervisor (Male). |

---

**[ [Diagram Alert: Flowchart depicting the Epidemic Reporting and Notification Pathway. MPW(M) identifies early warning signals (e.g., clustering of fever with rash) $\rightarrow$ Submits 'S' (Suspected) forms $\rightarrow$ Immediate notification to Health Assistant (Male) & MO PHC $\rightarrow$ Rapid Response Team activation] ]**

> **Clinical Relevance:** 
> The MPW(Male) serves as the "eyes and ears" of the primary healthcare system. By directly conducting peripheral blood smear testing and executing the *"Fever = Malaria until proven otherwise"* protocol, they dramatically shorten the diagnosis-to-treatment turnaround time. Their grassroots active surveillance is the primary line of defense against the silent spread of epidemic-prone diseases, significantly reducing the *Basic Reproduction Number ($R_0$)* of outbreaks.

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
