---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1143
---

# Saquinavir

### Classification and Overview
Saquinavir (SQV) is an antiretroviral medication belonging to the class of [[protease inhibitors]] (PIs). It is utilized in the management and treatment of [[HIV  AIDS|HIV infection]] to suppress viral replication and preserve host immune function. 

### Mechanism of Action
Saquinavir works at a late stage of the HIV replication cycle by targeting the HIV protease enzyme.
*   **Target:** Binds directly to the active site of the viral aspartic protease enzyme.
*   **Polyprotein Cleavage Inhibition:** Prevents the cleavage of large precursor viral polyproteins, specifically the Gag and Gag-Pol polyproteins, into their functional structural proteins and active enzymes (like reverse transcriptase and integrase).
*   **Result:** This leads to the release of immature, non-infectious viral progeny, effectively halting further rounds of cellular infection.
*   **Key Distinctions:** Unlike nucleoside reverse transcriptase inhibitors (NRTIs), Saquinavir does not require intracellular activation via phosphorylation. It is highly effective in both newly and chronically infected cells.

> [!warning] Diagram Alert
> Flowchart illustrating the HIV life cycle, highlighting the late-stage blockade of viral polyprotein cleavage by protease inhibitors at the host cell membrane during viral budding

### Pharmacokinetics
The pharmacokinetic profile of Saquinavir limits its use as a standalone drug, mandating careful administration strategies. 

| Pharmacokinetic Parameter | Value/Characteristic |
| :--- | :--- |
| **Oral Bioavailability** | Poor (~13% to 15%) due to extensive first-pass metabolism. |
| **Effect of Food** | High-fat meals significantly increase the area under the curve (AUC) by roughly 570%. |
| **Plasma Protein Binding** | 98% bound to plasma proteins. |
| **Plasma Half-Life ($t_{1/2}$)** | Short, approximately 1-2 hours. |
| **Hepatic Metabolism** | Extensively metabolized by the hepatic cytochrome P450 system, primarily by CYP3A4. |
| **Autoinduction** | Does not auto-induce its own metabolism. |
| **Renal Excretion** | <3% excreted unchanged in the urine. |

### Therapeutic Use and Dosing Strategies
Because of its rapid clearance and extremely low bioavailability, Saquinavir is never used as monotherapy. 
*   **Ritonavir Boosting:** Saquinavir is almost universally co-administered with a low, sub-therapeutic dose of [[ritonavir]] (a boosted PI regimen). Ritonavir acts as a potent inhibitor of CYP3A4, which reduces the first-pass metabolism of Saquinavir, greatly increasing its bioavailability and decreasing its systemic clearance.
*   **Line of Therapy:** Protease inhibitors are generally avoided in first-line antiretroviral regimens to preserve future treatment options; they are largely reserved for patients who experience treatment failure with primary regimens.

### Adverse Effects
The side effect profile of Saquinavir aligns with the broader toxicities seen across the protease inhibitors class.
1.  **Metabolic Complications:**
    *   **Lipodystrophy syndrome:** Characterized by fat redistribution, including abdominal obesity, facial and limb wasting, and the development of a dorsocervical fat pad ("buffalo hump").
    *   **Dyslipidaemia:** Clinically significant elevations in serum triglycerides and cholesterol, often requiring dietary lipid restriction.
    *   **Insulin resistance:** May precipitate or exacerbate existing [[diabetes mellitus]].
2.  **Gastrointestinal and Neurological:**
    *   Gastrointestinal intolerance (nausea, vomiting, diarrhea).
    *   Headache, dizziness, asthenia (weakness).
    *   Paresthesias, specifically limb and facial tingling or numbness.
3.  **Dermatological:** Rashes are occasionally reported.

### Drug Interactions
*   **CYP450 Enzyme Interaction:** Because Saquinavir is metabolized by CYP3A4, drugs that induce this enzyme (such as [[rifampin]]) will rapidly clear the drug, rendering the antiretroviral therapy ineffective. 
*   **Predictability:** The use of ritonavir-boosted regimens creates complex, unpredictable interactions with many concurrent medications, meaning package inserts must be strictly consulted when co-prescribing.

> **Mnemonic for Saquinavir Profile:** 
> **S-Q-V**
> **S**tops polyprotein cleavage (late stage of viral replication).
> **Q**uickly metabolized by **CYP3A4** (needs Ritonavir boosting).
> **V**ery huge meal effect (absorption jumps 570% with high-fat food).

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
