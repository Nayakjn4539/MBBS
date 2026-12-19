---
status: Exam2
tags: []
subject: Community medicine - kpark
topic: Health Care Of The Community
up: 186.3
---

# Indian Public Health standards for Primary Health Centers

### Indian Public Health Standards (IPHS) for Primary Health Centers (PHCs)

The **Indian Public Health Standards (IPHS)** are a set of uniform standards prescribed by the Government of India to ensure the delivery of high-quality, comprehensive, and equitable primary health care services. PHCs are the cornerstone of rural health services and act as the first point of contact between the village community and a qualified public sector doctor.

> [!warning] Diagram Alert
> A flowchart showing the organizational structure of a Primary Health Center (PHC), illustrating its downward linkage to 6 Sub-Centers and upward referral linkage to a 30-bedded Community Health Center (CHC)

#### 1. Population Norms
A PHC is established based on specific population coverage guidelines and acts as a referral unit for **6 Sub-Centers**.

| Location Type | Population Covered |
| :--- | :--- |
| **Plain / Rural Areas** | 30,000 |
| **Hilly / Tribal / Desert / Difficult Areas** | 20,000 |
| **Urban Areas (U-PHC)** | 50,000 |

#### 2. Categorization of PHCs
To streamline service delivery, PHCs are categorized based on their delivery caseload:
*   **Type A PHC:** Conducts **< 20 deliveries per month**.
*   **Type B PHC:** Conducts **≥ 20 deliveries per month** (Requires 24×7 nursing/emergency hospital care facilities).

*(Note: Under the Ayushman Bharat scheme, existing PHCs are being upgraded to **Health and Wellness Centers (HWC-PHCs)** to provide 12 packages of Comprehensive Primary Health Care).*

#### 3. Minimum Assured Services 
To remember the core services guaranteed under IPHS for PHCs, use this handy mnemonic:

> **💡 Mnemonic: "MCH FANS Lab"** 
> *Think of the PHC having "**MCH FANS**" who love the "**Lab**"*

*   **M** – **M**edical Care
    *   **OPD Services:** 6 hours daily (4 hours morning, 2 hours afternoon/evening). Minimum 40 patients/doctor/day.
    *   **IPD Services:** Provision of **6 beds**.
    *   **24×7 Emergency:** First aid, stabilization, management of dog/snake/scorpion bites, trauma, and prompt referral.
*   **C** – **C**ommunicable & Non-Communicable Diseases
    *   Implementation of National Health Programmes (NTEP/RNTCP for DOTS, NVBDCP for vector control, NLEP for Leprosy, NPCDCS for screening Hypertension, Diabetes, and common Cancers).
    *   *Integrated Disease Surveillance Project (IDSP):* Weekly reporting in S, P, and L forms.
*   **H** – **H**ealth Education & School **H**ealth
    *   Behaviour Change Communication (BCC).
    *   Regular school check-ups (including eye, dental, deworming).
*   **F** – **F**amily Planning & MTP
    *   Distribution of contraceptives, IUD insertions, tubal ligation, non-scalpel vasectomy (NSV).
    *   Counselling for infertility and safe abortion services (MTP).
*   **A** – **A**YUSH Mainstreaming
    *   Provision of system-specific AYUSH preventive and curative care.
*   **N** – **N**utrition & MCH
    *   **Maternal Health:** Minimum 4 ANC visits, 24×7 delivery services (normal & assisted), manual removal of placenta, minimum 48 hours stay post-delivery.
    *   **Child Health:** Essential newborn care (Newborn Care Corner in labour room), exclusive breastfeeding promotion, IMNCI protocols, and Universal Immunization Programme (UIP).
    *   **Nutrition:** Coordinated with ICDS, management of anemia and Vitamin A deficiency.
*   **S** – **S**anitation & Safe Water Promotion
    *   Testing of water quality and disinfection of water sources.
*   **Lab** – Basic **Lab**oratory Services
    *   Routine urine and stool analysis.
    *   Routine blood tests (Hb%, TLC, DLC, Platelets, Bleeding/Clotting time).
    *   Rapid Diagnostic Tests (RDT) for Malaria, Pregnancy, Syphilis (RPR).
    *   Sputum testing for acid-fast bacilli (AFB).
    *   Rapid test kits for fecal contamination of water and chlorine estimation (Orthotolidine test).

#### 4. Human Resources / Staffing Pattern
The IPHS prescribes essential and desirable staffing norms. Below is the **Essential** minimum staff required:

| Designation | Type A PHC | Type B PHC |
| :--- | :--- | :--- |
| **Medical Officer (MBBS)** | 1 | 1 |
| **Medical Officer (AYUSH)** | 1 | 1 |
| **Nurse-Midwife (Staff Nurse)** | 3 | 4 |
| **Health Worker (Female) / ANM** | 1 | 1 |
| **Health Assistant (Male)** | 1 | 1 |
| **Health Assistant (Female) / LHV** | 1 | 1 |
| **Pharmacist (Allopathy + AYUSH)** | 2 | 2 |
| **Laboratory Technician** | 1 | 1 |
| **Health Educator** | 1 | 1 |
| **Clerks / Data Entry Operator** | 2 | 2 |
| **Multi-skilled Group D / Class IV** | 2 | 2 |
| **Total Essential Staff** | **15** | **16** |

*(Note: State governments may adjust the exact numbers based on local availability, aiming to transition towards the "Desirable" numbers which can go up to 21 for Type B PHCs).*

#### 5. Additional Key Requirements
*   **Rogi Kalyan Samiti (RKS):** Every PHC must have a patient welfare committee for the improvement of facility management and service provision.
*   **Citizen's Charter:** Must be prominently displayed at the entrance detailing available services, timings, free entitlements (drugs/diagnostics), and patient rights.
*   **Cold Chain Maintenance:** Must be equipped with Ice Lined Refrigerators (ILRs) and Deep Freezers (DFs) maintained between +2°C to +8°C for safe vaccine storage.

> **🏥 Clinical Relevance:** 
> By strictly adhering to IPHS norms, a PHC acts as a powerful triage and management center. For instance, an effectively run *Newborn Care Corner (NBCC)* at a Type B PHC can drastically reduce Perinatal Mortality Rates (PNMR) by ensuring immediate resuscitation of asphyxiated newborns. Furthermore, robust screening protocols at the PHC level catch silent killers like Essential Hypertension and Type 2 Diabetes early, preventing irreversible end-organ damage in the community.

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
