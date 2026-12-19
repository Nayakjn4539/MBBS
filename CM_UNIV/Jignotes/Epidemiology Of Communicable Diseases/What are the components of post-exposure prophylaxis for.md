---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 140
---

# What are the components of post-exposure prophylaxis for

# Post-Exposure Prophylaxis (PEP) for HIV

Post-Exposure Prophylaxis (PEP) is a comprehensive emergency medical response given to minimize the risk of infection following potential occupational or non-occupational exposure to blood-borne pathogens like HIV. 

### Key Components of PEP
1. **First Aid:** Immediate flushing and washing of the exposed wound or skin site with soap and water. For mucous membranes, flush generously with water. *Do not squeeze the wound, panic, or put fingers into the mouth.*
2. **Counseling and Risk Assessment:** Evaluating the severity of the exposure, the type of fluid involved, and the HIV status of the source. 
3. **HIV Testing and Counseling:** Baseline testing of the exposed person (with informed consent) and scheduling follow-up testing.
4. **Antiretroviral Therapy (ART):** Provision of a short-term course of antiretroviral drugs based on the risk assessment.
5. **Follow-up and Support:** Enhanced adherence counseling, psychological support, and clinical monitoring.

**Mnemonic to remember PEP Components:** 
**F**riendly **R**ats **T**ake **A**pple **F**ries 
(* **F**irst aid ➔ **R**isk assessment ➔ **T**esting ➔ **A**RT ➔ **F**ollow-up *)

### Eligibility and Indications
PEP is indicated for percutaneous injuries (e.g., needlestick injuries, sharp cuts) or contact of mucous membranes/non-intact skin with potentially infectious fluids. 

*   *<u>Potentially Infectious Fluids</u>:* Blood, semen, vaginal secretions, cerebrospinal fluid (CSF), synovial, pleural, peritoneal, pericardial, and amniotic fluids.
*   *<u>Non-Infectious Fluids</u>:* Faeces, nasal secretions, saliva, sputum, sweat, tears, urine, and vomitus are **not** considered infectious *unless they are visibly blood-stained*.

### Timing of Administration
*   PEP must be initiated **as soon as possible**, ideally within *<u>2 hours</u>* or less after exposure.
*   It should **not be delayed beyond 72 hours** post-exposure. 
*   *Crucial Action:* Do not delay the administration of PEP while waiting for the HIV test results of the source patient. 

### Recommended Treatment Regimens
A full course of PEP lasts for exactly **28 days**. Single-pill fixed-dose combinations (FDCs) are heavily preferred to improve adherence.

| Target Group | Preferred Backbone Regimen | Preferred Third Drug |
| :--- | :--- | :--- |
| **Adults & Adolescents** (>10 years & >30 kg) | **TDF** (Tenofovir) + **3TC** (Lamivudine) *or* FTC | **DTG** (Dolutegravir) *or* **LPV/r** (Lopinavir/ritonavir) *or* **ATV/r** (Atazanavir/ritonavir) |
| **Children** (<10 years) | **AZT** (Zidovudine) + **3TC** (Lamivudine) | **LPV/r** (Lopinavir/ritonavir) |

*(Note: Currently, the single-pill combination of **TDF + 3TC + DTG (TLD)** taken once daily is the highly preferred and most prescribed regimen for adults).*

### Management and Follow-up
*   **Adherence:** A strict 28-day prescription is given following the initial risk assessment. Enhanced adherence counseling is vital because missed doses can lead to prophylaxis failure. 
*   **Follow-up Testing:** The exposed individual must undergo repeat HIV testing **3 months** following the exposure to definitively confirm whether transmission was successfully aborted. 
*   **Toxicity Monitoring:** Patients must be monitored for side effects of ARV drugs, such as gastrointestinal distress, rashes, or renal parameter changes depending on the specific drugs used. Non-pregnant women of childbearing age should also be counseled on contraception.

### Clinical Relevance
**Why is the 72-hour window so strict?** 
In the absence of PEP, HIV replication primarily occurs locally in the regional lymph nodes within 48 to 72 hours after initial inoculation. This localized multiplication is followed by explosive systemic viremia within 72 to 120 hours. Initiating ART *before* the virus enters the systemic circulation is critical to halt replication and successfully abort the infection. 

> [!warning] Diagram Alert
> Flowchart depicting the algorithm for occupational HIV exposure management. The diagram should show a step-by-step pathway starting from immediate first aid, followed by source risk assessment (high vs. low risk), the decision to start a 2-drug vs. 3-drug PEP regimen, and concluding with a timeline for the 28-day drug course and the 3-month follow-up HIV testing schedule.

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
