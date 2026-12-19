---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1241
---

# Busulfan

**Busulfan** is a potent anticancer drug belonging to the pharmacological class of [[alkylating agents]]. It is primarily utilized in the treatment of specific hematological malignancies and serves as a critical component in conditioning regimens prior to stem cell transplantation. 

#### Mechanism of Action
*   **Target:** DNA molecules within the target cells.
*   **Action:** As an alkylating agent, it forms covalent bonds with the DNA bases, leading to intrastrand and interstrand DNA cross-linking.
*   **Effect:** This physical cross-linking prevents the separation of DNA strands, profoundly inhibiting [[DNA replication]] and RNA transcription. Ultimately, this structural damage triggers [[apoptosis]] (programmed cell death) in rapidly dividing [[Molecualr Basis of Cancer|cancer cells]].

> [!warning] Diagram Alert
> Flowchart illustrating the alkylation of DNA bases by busulfan, showing the formation of interstrand and intrastrand cross-links leading to cell apoptosis

#### Administration and Dosage
Busulfan can be administered systemically via multiple routes depending on the clinical requirement:
| Route | Dosage Guidelines & Comments |
| :--- | :--- |
| **Oral Administration** | The standard oral dose for maintenance or chronic therapy is typically 2–6 mg/day. |
| **Intravenous Infusion (IV)** | Can be administered intravenously, which is often utilized for targeted daily administration in an outpatient clinic setting or during high-dose conditioning regimens. |

#### Important Adverse Effects
The use of busulfan carries a distinct and potentially severe toxicity profile that necessitates close clinical monitoring:
*   **Pulmonary Fibrosis:** Often colloquially referred to as "busulfan lung," this is a classic, severe, and potentially life-threatening complication characterized by progressive scarring of the lung tissue.
*   **[[Seizures]] (Neurotoxicity):** High-dose busulfan therapy crosses the Blood-Brain Barrier and is significantly neurotoxic. It can precipitate seizures in up to 10% of patients if an adequate seizure prophylaxis (such as [[phenytoin]] or a benzodiazepine) is not administered concurrently.
*   **Myelosuppression:** As expected with alkylating agents, dose-dependent depression of the bone marrow occurs, manifesting as [[leukopenia]], [[Drug Induced Thrombocytopenia\|thrombocytopenia]], and [[Definition and Classification of Anemia|anemia]].

#### Mnemonic for Busulfan Toxicities
> **BUS**ulfan causes a **BUSTED LUNG** and a **BUSTED BRAIN**:
> **B** - **B**reathlessness (**Pulmonary fibrosis**)
> **U** - **U**ncontrolled shaking (**Seizures** at high doses)
> **S** - **S**uppressed marrow (**Myelosuppression**)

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
