---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 914
---

# Prophylactic Use of Antimicrobials

### General Principles of Antimicrobial Prophylaxis

[[Mycobacterium Tuberculosis#Prophylaxis|Prophylaxis]] involves the administration of antimicrobial agents to prevent the onset of an infection before it becomes clinically manifest, rather than treating an established infection. 

*   **Risk vs. Benefit:** The indiscriminate use of antibiotics can lead to severe consequences, such as the emergence of antibiotic resistance, superinfection (e.g., *[[Clostridium difficile]]* infection), and drug toxicity. Therefore, prophylactic use is strictly restricted to clinical scenarios where the potential benefits heavily outweigh the risks.
*   **Targeted Approach:** Effective prophylaxis should be directed against the most likely pathogen expected to cause the infection, rather than attempting the impossible task of eradicating every potential microorganism.
*   **Narrow Spectrum & Short Duration:** Always utilize antibiotics with the narrowest appropriate spectrum and for the shortest duration necessary to provide adequate protection.

### Categories of Prophylactic Use

Antimicrobial prophylaxis is broadly classified into two major categories: preventing specific infections in susceptible individuals and preventing infections in high-risk clinical situations.

#### 1. Prevention of Specific Infections (Targeted Prophylaxis)
This approach is highly satisfactory because the specific pathogen and its sensitivity are known.

| Clinical Condition | Preferred Drug(s) | Rationale / Target Population |
| :--- | :--- | :--- |
| **[[Rheumatic fever]]** | Benzathine penicillin | Prevents recurrence of infection by Group A streptococci. |
| **[[Tuberculosis]]** | [[Isoniazid]] | Administered for 6 months to susceptible contacts of open cases (e.g., children, patients with [[HIV  AIDS\|HIV infection]]). |
| **[[Meningococcal meningitis]]** | [[Rifampin]], [[Ciprofloxacin]], or [[Antibacterials that Inhibit Cell Wall Synthesis\|Ceftriaxone]] | Protects close contacts during an epidemic. |
| **[[Malaria]]** | [[Mefloquine]] or [[Doxycycline]] | [[Influenza#Chemoprophylaxis\|Chemoprophylaxis]] for travelers visiting highly endemic areas. |
| **HIV infection** | [[Tenofovir]] + [[Emtricitabine]] Â± [[Lopinavir]]/[[Atazanavir]] | [[Measles containing vaccine#Post-Exposure Prophylaxis\|Post-exposure prophylaxis]] for healthcare workers following a [[needle stick injury]]. |
| **[[Pneumocystis jirovecii Pneumonia\|Pneumocystis jiroveci pneumonia]]** | [[Cotrimoxazole]] | Protects immunocompromised patients (e.g., those with [[AIDS]], leukaemia, or organ transplant recipients). |
| **[[Cholera]]** | [[Antibacterials that Cause misreading of m-RNA\|Tetracycline]] | Given to close contacts of an infected patient. |
| **[[Influenza]]** | [[Oseltamivir]] | Used for close contacts during an influenza epidemic. |
| **Mycobacterium avium complex (MAC)** | [[Azithromycin]] or [[Clarithromycin]] | Protects patients with AIDS who have a severely low [[Antiretroviral Drugs\|CD4 count]]. |

#### 2. Prevention in High-Risk Situations
Prophylaxis is utilized when a medical procedure or underlying condition strongly predisposes a patient to bacterial entry and subsequent infection.

*   **[[Infective Endocarditis]] Prevention:** Patients with valvular defects or artificial heart valves undergoing dental extraction, [[tonsillectomy]], or [[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]] are at risk of transient bacteremia. 
    *   *Regimen:* A single dose of [[Amoxicillin]] or [[Clindamycin]] is administered shortly before the procedure to prevent seeding on the heart valves.
*   **Urinary Tract Instrumentation:** Patients undergoing catheterization or urinary tract instrumentation may receive Cotrimoxazole, [[Norfloxacin]], or [[Ampicillin]] to decrease the risk of urinary tract infection.
*   **Recurrent Urinary Tract Infections (UTI):** Patients with anatomical abnormalities of the urinary tract may require long-term prophylaxis with [[Nitrofurantoin]] or Cotrimoxazole.

---

### Surgical Prophylaxis

Surgical procedures break the skin barrier, allowing normal flora or hospital pathogens to enter sterile tissues. Prophylactic antibiotics are highly effective at decreasing the incidence of [[surgical site infection]].

*   **Timing of Administration:** Usually, a single dose of an intravenous antibiotic is required **60 minutes before the surgical incision**. 
*   **Pharmacokinetic Goal:** The medication must be timed so that peak blood levels are present exactly when the clot is forming in the surgical wound, and the drug should remain present throughout the duration of the procedure.
*   **Drug of Choice:** Cefazolin (a first-generation [[cephalosporin]]) is widely employed for most clean and clean-contaminated surgeries, including procedures involving a surgical prosthesis like artificial joints or valves.
*   **Duration:** The duration of prophylaxis should be strictly controlled. Routine postoperative administration is discouraged. If prophylaxis must be continued for longer than 24 hours, it must be clearly documented with clinical reasoning in the patient's notes to prevent antibiotic resistance. For dirty/contaminated wounds (e.g., road traffic accidents or perforated viscera), therapeutic regimens may be continued for up to 5 days.

> [!warning] Diagram Alert
> Flowchart demonstrating the timeline of surgical antimicrobial prophylaxis: Patient preparation -> 60 minutes prior to incision (Administer single dose IV Cefazolin) -> Surgical Incision -> Surgery completion -> Discontinue antibiotics within 24 hours unless the wound is contaminated

---

### Mnemonics for Exam Preparation

To easily recall the major indications for antimicrobial prophylaxis, remember the mnemonic **"CHEMIST P"**:

*   **C** - **Cholera** (Prophylaxis: Tetracycline)
*   **H** - **HIV infection** & **[[HSV Infection|Herpes simplex]]** (Prophylaxis: Tenofovir-based regimens & [[Acyclovir]])
*   **E** - **Endocarditis** (Prophylaxis: Amoxicillin before dental work)
*   **M** - **[[Acute Bacterial Meningitis|Meningitis]]** & **Malaria** (Prophylaxis: Rifampin/Ceftriaxone & Mefloquine)
*   **I** - **Influenza** (Prophylaxis: Oseltamivir)
*   **S** - **[[Prophylactic Use of Antimicrobials#Surgical Prophylaxis|Surgical prophylaxis]]** (Prophylaxis: Cefazolin 60 mins prior)
*   **T** - **Tuberculosis** (Prophylaxis: Isoniazid for contacts)
*   **P** - **Pneumocystis jiroveci pneumonia** (Prophylaxis: Cotrimoxazole)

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
---
