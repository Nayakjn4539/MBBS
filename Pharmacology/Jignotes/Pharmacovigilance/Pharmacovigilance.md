---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacovigilance
up: 50
---

# Pharmacovigilance

### Definition and Core Principles
Pharmacovigilance is defined by the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) as the science and activities relating to the detection, assessment, understanding, and prevention of [[Oral Contraceptive Pills#Adverse Effects|adverse effects]] or any other drug-related problems. It primarily deals with the epidemiologic study of adverse drug effects to ensure the safe and rational use of medicines.

*Mnemonic to remember the core components of Pharmacovigilance:*
**DAUP** – **D**etection, **A**ssessment, **U**nderstanding, **P**revention.
*(Think: **D**octors **A**lways **U**nderstand **P**revention)*

### Rationale and Objectives
Since clinical trials (Phases I to III) are conducted on a limited number of selected patients under strictly controlled conditions, many potential [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]] (ADRs) go undetected until the drug is released to the general public.
*   **Primary Aim:** To reduce the risk of drug-related harm to the patient and ensure public safety.
*   **Key Objectives:**
    *   Early detection of unknown drug safety problems and interactions.
    *   Providing updated drug safety information to healthcare professionals and other stakeholders.
    *   Upgrading package insert information and disseminating warnings.
    *   Instituting product recalls, market withdrawals, or marketing restrictions if a drug proves hazardous.

### Scope of Pharmacovigilance
The scope extends beyond standard pharmaceutical products to include several specialized domains:
*   **Pharmaceutical products:** All synthetic and natural drugs in the market.
*   **Biologicals and Vaccines:** Monitoring immune responses and biological adverse events.
*   **Herbal drugs and Cosmetics:** Expanding safety profiles to non-allopathic and aesthetic products.
*   **Haemovigilance:** Adverse events reported with the administration of [[blood]] and blood components/products.
*   **Biovigilance:** Adverse events or reactions occurring during tissue, organ, and cell therapy transplantation.
*   **Materiovigilance:** ADRs and malfunctions related to biological devices and medical devices.

### The ADR Reporting System
Reporting is mandatory for pharmaceutical manufacturers during clinical trials (Phases I to IV) and post-marketing. Furthermore, any healthcare professional (doctors, dentists, nurses, pharmacists) and even patients can report suspected Adverse Drug Reactions.

> [!warning] Diagram Alert
> Flowchart illustrating the flow of ADR information from the patient level to the international database

**Workflow of ADR Reporting (with special reference to the Pharmacovigilance Programme of India - PvPI):**
1.  **Patient Level:** Patient presents with an ADR to a healthcare facility, where it is treated.
2.  **Data Entry:** The healthcare provider reports the event using a specialized software tool called **VigiFlow**, which is available at hospitals and medical colleges.
3.  **National Level:** The information is processed by the **National Coordinating Centre (NCC)** located at the **Indian Pharmacopoeia Commission (IPC)** in Ghaziabad.
4.  **Regulatory Action:** The NCC forms a conclusive ADR report and sends it to the **Central Drugs Standard Control Organization (CDSCO)** in New Delhi. The CDSCO can take regulatory actions, such as banning the drug or issuing warnings.
5.  **International Level:** Data is finally transmitted to the international pharmacovigilance center, the **Uppsala Monitoring Centre (UMC)** in Sweden, which maintains the world's largest database of pharmacovigilance called **VigiBase**.

### Causality Assessment and Severity Grading
To determine if a reported adverse event was actually caused by the suspected drug, standardized scales and algorithms are utilized by pharmacovigilance centers.

| Assessment Type | Standard Scales/Tools Used | Purpose |
| :--- | :--- | :--- |
| **Causality Assessment** | **Naranjo's scale** (Naranjo algorithm), **WHO scale** | To objectively determine the probability that a specific drug caused a specific adverse event. |
| **Severity Grading** | **Modified Hartwig scale** | To categorize the intensity of the ADR (e.g., mild, moderate, severe, lethal) and its impact on patient health. |

### Methods of Post-Marketing Surveillance
Pharmacovigilance relies on various epidemiological and observational methods:
*   **Spontaneous reporting systems:** Relies on voluntary submission of case reports by clinicians. It is the fastest and least expensive way to identify rare, severe adverse events that have a close temporal relation with drug exposure (e.g., [[anaphylaxis]], [[Stevens-Johnson syndrome]]).
*   **[[Cohort Study|Cohort studies]] & Prescription event monitoring:** Observational studies tracking groups of patients receiving a specific drug to discover uncommon adverse effects missed during formal trials.
*   **Observational pharmacoepidemiologic studies:** Utilizing real-world data from electronic health records and insurance databases (e.g., the FDA Sentinel Initiative) to establish relationships between drugs and potential adverse events.

### Limitations and Challenges of Spontaneous Reporting
While spontaneous reporting is the backbone of pharmacovigilance, it faces significant inherent challenges:
*   **Underreporting:** It is estimated that only about 6% of ADRs are reported, highly biased by factors like media coverage and the drug's time on the market.
*   **Unknown Denominator:** Databases of spontaneous reports lack data on the total number of patients exposed to the drug, making it impossible to calculate true event rates or directly compare risks between medications.
*   **Incomplete Information:** Individual case safety reports (ICSRs) frequently lack critical clinical data (e.g., past medical history, concomitant medications, timing of drug initiation).
*   **Difficulty Detecting Common Events:** Spontaneous reporting systems struggle to detect small-to-moderate risk increases for common conditions (like [[Myocardial Infarction)|myocardial infarction]] in the elderly) because such events are often attributed to underlying patient comorbidities rather than the drug.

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
