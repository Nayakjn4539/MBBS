---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1232
---

# Mechlorethamine

### Overview and History
Mechlorethamine (also known as mustine or nitrogen mustard) is a highly reactive, classical anticancer drug belonging to the class of [[alkylating agents]]. It holds historical significance as it was developed from the vesicant nitrogen mustard gas used during World War I. Its discovery that it caused profound lymphocytopenia paved the way for its introduction as the first clinically used antineoplastic agent for lymphatic cancers.

> [!warning] Diagram Alert
> mechanism of DNA cross-linking and alkylation by nitrogen mustards

### Mechanism of Action
*   **Target:** [[DNA]] 
*   **Process:** Mechlorethamine acts via **bifunctional alkylation**. It undergoes spontaneous chemical transformation to form highly reactive intermediate compounds. 
*   These reactive species covalently bind to the nitrogen atoms (specifically the N-7 position of guanine) on the DNA bases.
*   This causes intra-strand and inter-strand **DNA cross-linking**, which prevents DNA unwinding, halts replication, and ultimately triggers [[apoptosis]] in rapidly proliferating cancer cells.

### Pharmacokinetics and Administration
*   **Route of Administration:** 
    *   **Intravenous route (IV):** Must be given strictly via slow IV injection for systemic cancers because it is a direct vesicant and highly irritant compound. 
    *   **Topical administration:** Applied directly to the skin as a specially compounded solution for specific skin-localized lymphomas.
*   **Stability:** It is the most reactive of the [[nitrogen mustards]] and is highly unstable in solution; it must be mixed immediately before administration.

### Clinical Indications
Though its systemic use has largely been replaced by safer alternatives like [[cyclophosphamide]], it still has specific clinical applications:

1.  **[[Hodgkin Lymphoma]]:** Historically used as a core component of the famous **MOPP regimen** (Mechlorethamine, Oncovin/[[Vincristine]], [[Procarbazine]], and [[Prednisolone]]).
2.  **Cutaneous T-cell lymphoma (CTCL):** Applied topically to affected skin lesions. 
3.  **Other Lymphatic cancers:** Occasionally used for palliative treatment in certain solid and hematological malignancies.

### Adverse Effects & Toxicity
Mechlorethamine exhibits a high toxicity profile, severely affecting rapidly dividing normal host cells.

*   **Vesicant action:** If the drug extravasates (leaks out of the vein) during IV administration, it causes severe [[tissue necrosis]], pain, blistering, and sloughing. 
*   **Bone marrow suppression (Myelosuppression):** Dose-limiting toxicity leading to severe [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]]. 
*   **Gastrointestinal Toxicity:** Severe nausea, vomiting, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and gut ulcerations.
*   **Reproductive Toxicity:** Causes amenorrhoea in females and reduced [[spermatogenesis]] in males (often leading to irreversible sterility).
*   **Dermatological Effects:** [[Alopecia Areata|Alopecia]] (hair loss).
*   **Carcinogenicity:** Like other alkylating agents, it is highly mutagenic and leukemogenic, carrying a risk of inducing **secondary malignancies** (e.g., acute leukemia) years after treatment.

### Summary of Mechlorethamine Profile

| Pharmacological Feature | Description |
| :--- | :--- |
| **Drug Class** | Alkylating agents (Nitrogen mustards) |
| **Mechanism** | DNA alkylation and cross-linking |
| **Major Indications** | Hodgkin lymphoma, Cutaneous T-cell lymphoma |
| **Primary Toxicities** | Myelosuppression, tissue necrosis (extravasation), sterility |
| **Metabolism/Excretion** | Rapid chemical degradation; metabolites excreted via kidneys |

### Mnemonic for Mechlorethamine
Remember the key features of the drug with the word **MUSTARD**:
*   **M** - **Myelosuppression** (major dose-limiting toxicity)
*   **U** - **Ulcerations** of the GI tract
*   **S** - **Spermatogenesis** reduction & **Secondary malignancies**
*   **T** - **Topical application** (for CTCL)
*   **A** - **Alopecia** and **Amenorrhoea**
*   **R** - **Reactive vesicant** (causes severe pain and necrosis if it leaks from the vein)
*   **D** - **DNA cross-linking** (mechanism of action)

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
