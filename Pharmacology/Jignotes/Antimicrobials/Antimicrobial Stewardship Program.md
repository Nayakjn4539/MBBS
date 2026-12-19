---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 916
---

# Antimicrobial Stewardship Program

**Definition and Core Objectives**
An Antimicrobial Stewardship Program (ASP) is a coordinated program designed to promote the appropriate use of antimicrobial agents, reduce their overuse, and prevent the development of [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]]. 
*   **Primary Goal:** To control and supervise the use of antibiotics to decrease the emergence and spread of multidrug-resistant organisms (MDROs).
*   **Secondary Goals:** Improve patient outcomes, reduce healthcare costs, and decrease [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]] (e.g., Clostridium difficile infection).

**General Antibiotic Use Guidelines (Pillars of Stewardship)**

1. **Diagnostic Stewardship:**
   * All antibiotic therapy initiations should be done *after* sending appropriate samples for microbial cultures.
   * Any changes in antibiotics should only be done after receiving the culture report.
   * Utilize rapid tests (e.g., Gram stain, [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]], MALDI-TOF mass spectrometry) to determine therapeutic choices when a decision on empiric therapy is urgently required.

2. **Documentation and Allergy Tracking:**
   * The exact indication for all antibiotics must be documented on the drug chart by the prescriber.
   * The specific diagnosis and indicators for making the diagnosis (e.g., increased white blood cell count, temperature >38°C, evidence of inflammation, fluid collection, elevated [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]]) should be clearly documented in the medical notes.
   * Record all drug allergies prominently (in red ink) in the allergy box on the patient's case sheet prior to prescribing.

3. **Drug Selection and Optimization:**
   * Use simple, generic antibiotics first whenever possible.
   * Avoid widespread use of broad-spectrum antibiotics (e.g., amoxicillin-clavulanate, [[Fluroquinolones|fluoroquinolones]], and cephalosporins) when standard, less-expensive alternatives remain effective. Overuse increases the risk of Clostridium difficile infection, methicillin-resistant Staphylococcus aureus (MRSA), and resistant [[Treatment of Urinary Tract Infections|urinary tract infections]].
   * Avoid widespread use of Antimicrobials, especially those agents that are also available as systemic preparations.
   * The dose and duration of treatment should be established based on guidelines but modified by consultants based on specific clinical scenarios.

4. **De-escalation and Expert Consultation:**
   * **De-escalate** (step down) antimicrobials to the narrowest spectrum, most efficacious, and most cost-effective option as soon as culture reports and antimicrobial susceptibility testing results are available.
   * If no step-down is availed, the reason must be documented and is subject to clinical audit.
   * Seek advice from a microbiologist and/or infectious disease physician if the current treatment is apparently failing, rather than blindly switching to an alternative antimicrobial agent.

> [!warning] Diagram Alert
> Flowchart showing the stepwise approach to antimicrobial stewardship from empiric therapy to targeted de-escalation based on culture reports

**Categorization of Antimicrobial Usage**
Healthcare facilities (HCF) must categorize the usage of antibiotics based on the local antibiogram and in consultation with the Drugs and Therapeutic Committee (DTC). 

| Usage Category | Description | Examples / Implications |
| :--- | :--- | :--- |
| **Standard / Unrestricted Access** | First-line agents for common bacterial infections. Can be prescribed by any treating physician. | Narrow-spectrum [[penicillins]], basic macrolides. |
| **Under Surveillance** | Antibiotics monitored for trends in utilization and emerging resistance patterns. | Cephalosporins, fluoroquinolones. |
| **Restricted / Limited Access** | Reserve antibiotics requiring pre-authorization or clinical justification from an infectious disease physician. | Carbapenems, [[vancomycin]], [[linezolid]], polymyxins. |

**Pharmacokinetic & Pharmacodynamic (PK/PD) Considerations in Stewardship**
Stewardship programs ensure that dosing is optimized based on the clearance of the drug and its killing characteristics:
*   **Concentration-dependent killing:** Maximize peak concentration for efficacy (e.g., [[aminoglycosides]], fluoroquinolones).
*   **Time-dependent killing:** Maximize the duration of time the drug concentration remains above the minimum inhibitory concentration (MIC) (e.g., beta-lactam antibiotics).

### Mnemonic for Antimicrobial Stewardship
To easily recall the core principles of an effective stewardship program, remember to **A.U.D.I.T.** the antibiotics:
*   **A**ssess allergies and indications before prescribing.
*   **U**se narrow-spectrum generic antibiotics first.
*   **D**ocument specific diagnosis and clinical indicators.
*   **I**nitiate after sending samples for microbial cultures.
*   **T**ailor / De-escalate therapy based on culture reports.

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
