---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1249
---
# Procarbazine

### Overview & Classification
Procarbazine is an orally active antineoplastic agent classified as a methylhydrazine derivative. While it is not a classical member of the [[alkylating agents]], it shares similar properties and ultimately functions through DNA alkylation. It is primarily utilized as a component of combination chemotherapy regimens for specific hematological malignancies and central nervous system tumors.

### Mechanism of Action
Procarbazine is a prodrug that requires metabolic activation to exert its cytotoxic effects.
*   **Metabolic Activation:** It undergoes hepatic oxidative metabolism mediated by [[cytochrome P450]] (CYP) enzymes. This converts the parent drug into active intermediate metabolites, including azo intermediates, methylazoxy intermediates, and benzylazoxy intermediates.
*   **DNA Methylation & Damage:** These intermediates yield highly reactive alkylating species (specifically methylating species) within the target tumor cells. This causes methylation and depolymerization of [[DNA]], leading to severe chromosomal damage (such as chromatid breaks and chromosomal translocations).
*   **Cell Cycle Effects:** It inhibits [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]], and interferes with cellular [[mitosis]] specifically during the interphase of the [[cell cycle]].

> [!warning] Diagram Alert
> Flowchart showing the metabolic activation of Procarbazine by hepatic CYP enzymes into reactive methylating species and subsequent DNA damage

### Pharmacokinetics (ADME)
*   **Route of Administration:** Orally active.
*   **Metabolism:** Extensively metabolized in the liver by CYP enzymes to generate its active alkylating metabolites. 
*   **Special Considerations:** In patients with brain tumors, the concurrent use of antiseizure drugs that induce hepatic CYP enzymes does not significantly alter the pharmacokinetics of the parent drug.

### Therapeutic Uses
Procarbazine is rarely used as a single agent due to rapid resistance; it is highly effective when used in established combination regimens:
1.  **Hodgkin's disease:** A classic component of the MOPP regimen (Nitrogen mustard, Oncovin/Vincristine, Procarbazine, and Prednisone).
2.  **Malignant brain tumors:** Highly effective for gliomas, often used as part of the PCV regimen (Procarbazine, CCNU/Lomustine, and Vincristine).
3.  **Other [[Lymphoma|lymphomas]]:** Used as an alternative drug for related lymphatic cancers.

### Dosage & Available Brands
*   **Standard Dose:** 100 mg/mÂ²/day for 14 days in a 28-day cycle.
*   **Brands:** *INDICARB*, *NEOZINE*, *P-CARZINE* (typically available as 20 mg or 50 mg capsules).

### Adverse Effects & Toxicity
*   **Myelosuppression:** Dose-limiting toxicity presenting prominently as leucopenia and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Gastrointestinal toxicity:** [[Vomiting]] and nausea are prominent.
*   **[[Effects of Alcohol#Central Nervous System Effects|Central Nervous System Effects]]:** Produces [[sedation]] and can exacerbate the effects of other central nervous system depressants.
*   **Reproductive toxicity:** High risk of sterility, particularly in males.
*   **Secondary malignancies:** Because it causes extensive DNA damage, procarbazine exhibits strong mutagenic potential and carcinogenic potential, predisposing patients to secondary [[Leukemia|leukemias]].

### Drug and Food Interactions
Procarbazine has unique and highly testable interactions that must be carefully managed:
*   **Monoamine oxidase inhibitor (MAOI) Activity:** It acts as a weak MAOI. Co-administration with sympathomimetic agents or consumption of tyramine-containing foods (e.g., aged cheese, wine) can precipitate severe [[Systemic hypertension|hypertension]].
*   **Disulfiram-like reaction:** Concurrent consumption of alcohol causes a severe reaction characterized by hot flushing, nausea, and [[Sweating Mechanism|sweating]].

### Mechanism of Resistance
Tumor resistance to procarbazine develops very rapidly when it is administered as monotherapy.
*   **Target Repair Mechanism:** Resistance is primarily mediated by the increased expression of the DNA repair enzyme O6-methylguanine-DNA methyltransferase (MGMT).
*   **Action:** MGMT actively removes the methyl groups added to the guanine residues of the DNA, effectively repairing the drug-induced damage and allowing the [[Molecualr Basis of Cancer|cancer cells]] to survive.

---
### ðŸ’¡ Mnemonic to Remember Procarbazine Toxicities & Interactions: 
**"HARM"**
*   **H**ypertension (due to weak MAO inhibition when combined with tyramine)
*   **A**lcohol intolerance (Disulfiram-like reaction causing hot flushing)
*   **R**eproductive failure (Sterility) & Risk of secondary cancers (Carcinogenic)
*   **M**yelosuppression & MOPP regimen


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
