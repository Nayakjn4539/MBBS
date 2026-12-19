---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 456
---

# Anti-microbial Stewardship

### Antimicrobial Stewardship (AMS)

**Antimicrobial Stewardship** is a coordinated programmatic intervention designed to improve and measure the appropriate use of antimicrobial agents by promoting the selection of the optimal antimicrobial drug regimen, dose, duration of therapy, and route of administration. It is a core component of the Hospital Infection Control program aimed at combating [[Enterococcal infections#Antimicrobial Resistance|Antimicrobial Resistance]] (AMR).

#### Role of the Hospital Infection Control Committee (HICC)
The [[Hospital Infection Control Committee]] plays a central role in implementing and supervising the stewardship program. Its primary functions include:
*   **Developing Policies:** Formulates, reviews, and updates antibiotic policies and procedures tailored to the hospital's needs.
*   **Monitoring Usage:** Tracks and audits antibiotic usage across various clinical departments.
*   **Advisory Role:** Advises the Medical Superintendent on matters related to the proper and rational use of antibiotics.
*   **Remedial Measures:** Recommends targeted interventions when antibiotic resistant strains (e.g., Methicillin-resistant Staphylococcus aureus or Vancomycin-resistant Enterococci) are detected during surveillance.

#### Framing the Antimicrobial Policy
The creation of an effective antimicrobial policy is a highly collaborative process led by the Antimicrobial Stewardship Team (AMS team). The correct and established method for framing this policy involves:

1.  **Internal Discussion:** The AMS team discusses the current clinical challenges and goals.
2.  **Standard Guidelines:** The team drafts the initial policy based on national or international standard guidelines.
3.  **Local Data Integration:** The guidelines are strictly adapted according to the local AMR pattern (the specific antimicrobial susceptibility profile prevalent in the hospital).
4.  **Clinical Consensus:** The drafted policy is discussed with individual clinicians and department heads to gather their suggestions before final implementation.

> [!warning] Diagram Alert
> Flowchart depicting the step-by-step process of framing an antimicrobial policy by the AMS team, starting from guideline review, integration of local AMR data, to clinician consultation and final rollout.

#### Factors Contributing to Antimicrobial Resistance
To effectively manage stewardship, the team must address the root causes of acquired resistance:
*   **Irrational Prescription:** Use of antibiotics by doctors without following the antimicrobial susceptibility report.
*   **Poor Infection Control:** Inadequate [[hand hygiene]] and poor sanitary conditions facilitate the transmission of multidrug-resistant organisms.
*   **Over-the-Counter Sales:** Uncontrolled sale of antibiotics without appropriate medical prescriptions.
*   **Inadequate Dosage/Duration:** Sub-lethal doses or incomplete courses allow resistant mutants to survive and proliferate.

*Mnemonic to remember drivers of resistance:* **"I P O U"**
*   **I**rrational prescription
*   **P**oor infection control
*   **O**ver-the-counter sales
*   **U**nder-dosing/Uncompleted courses

#### Core Components of Stewardship Interventions

**1. Empiric vs. Targeted Therapy**
Stewardship heavily relies on transitioning patients from broad-spectrum empiric therapy to narrow-spectrum targeted therapy as soon as laboratory results are available.

| Therapy Type | Characteristics | Clinical Application |
| :--- | :--- | :--- |
| **Empiric Therapy** | Broad-spectrum, initiated before pathogen identification. | Severe infections (e.g., bacterial meningitis, [[septic shock]]) where treatment cannot be delayed. |
| **Targeted Therapy** | Narrow-spectrum, based on confirmed culture and sensitivity testing. | De-escalation step once the specific pathogen and its AMR pattern are identified. |

**2. Antimicrobial Susceptibility Testing (AST)**
AST is only performed for isolated pathogenic bacteria and *never* for commensal bacteria (normal flora). It dictates the targeted therapy choices.
*   **Disk Diffusion Methods:** 
    *   *Kirby-Bauer disk diffusion method*: Disks impregnated with antibiotics are placed on Mueller-Hinton agar; the zone of inhibition determines susceptibility.
    *   *Stokes disk diffusion method*: Compares the test organism directly with a control strain on the same plate.
*   **Dilution Tests:** 
    *   Determines the **Minimum Inhibitory Concentration (MIC)** (lowest concentration that prevents visible growth) and **Minimum Bactericidal Concentration (MBC)** (lowest concentration that kills 100% of bacteria).
*   **Automated Systems:** Systems like the Vitek System use miniature compartments to measure metabolic activity and simultaneously determine biochemical identification and AST.
*   **Molecular Methods:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) detects specific drug-resistant genes (e.g., *mecA* gene for [[Staphylococcal infections|MRSA]], *rpoB* gene for rifampicin resistance in [[Mycobacterium tuberculosis]]).

**3. Multidrug Therapy**
In specific infections, AMS promotes the use of combined antimicrobial agents to prevent the spontaneous mutation and emergence of drug-resistant strains. 
*   *Examples:* [[Ritonavir|Highly active antiretroviral therapy]] (HAART) for [[Human immunodeficiency virus]] (HIV) and multidrug regimens (HRZE) for [[Tuberculosis]].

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
