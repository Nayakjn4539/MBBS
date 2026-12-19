---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1248
---

# Methylhydrazine

### Methylhydrazine Derivatives: [[Procarbazine]]

Procarbazine (also known as N-methylhydrazine or MIH) is an anticancer drug classified as a methylhydrazine derivative. While not a classical alkylating agent, its pharmacological properties are highly similar, primarily exerting its cytotoxic effects through monofunctional DNA alkylation.

#### Mechanism of Action
*   **Prodrug Activation:** Procarbazine is inactive in its original form and requires metabolic conversion. It is activated via [[cytochrome P450]]-mediated hepatic oxidative metabolism into highly reactive alkylating species.
*   **DNA Methylation:** The activated metabolites methylate and depolymerize [[DNA]].
*   **Chromosomal Damage:** This methylation causes profound chromosomal damage, including chromatid breaks and translocations, effectively inhibiting nucleic acid synthesis and triggering [[apoptosis]] in rapidly dividing cells.

> [!warning] Diagram Alert
> mechanism of action of procarbazine showing hepatic activation by cyp450 followed by dna methylation and subsequent strand breaks

#### Mechanisms of Resistance
*   Resistance to procarbazine develops rapidly when it is utilized as a single agent.
*   The primary mechanism of resistance involves the increased cellular expression of the DNA repair enzyme MGMT (O-6-methylguanine-DNA methyltransferase), which actively repairs the methylation on guanine residues, neutralizing the drug's effect.

#### Therapeutic Uses
*   **[[Hodgkin lymphoma]]:** Extensively used as a critical component in combination chemotherapy regimens (such as the MOPP regimen) for the treatment of Hodgkin lymphoma and related [[Lymphoma|lymphomas]].
*   **Brain tumors:** Its ability to cross the blood-brain barrier makes it a useful alternative or adjunctive agent for malignant gliomas.

#### Unique Properties and Drug Interactions
Procarbazine exhibits several unique systemic and metabolic properties that necessitate careful patient monitoring and strict lifestyle modifications:
*   **Monoamine oxidase inhibitor (MAOI) Activity:** It functions as a weak MAOI. This can lead to potentially severe central nervous system effects, including [[sedation]]. Patients require dietary restrictions to avoid tyramine-rich foods (to prevent a hypertensive crisis or "cheese reaction") and must avoid co-administration with interacting sympathomimetic drugs.
*   **Disulfiram-like reaction:** Concurrent consumption of alcohol triggers a severe disulfiram-like reaction, characterized by intense hot flushing, nausea, and vomiting.

#### Adverse Effects
*   **Hematological Toxicity:** Prominent and dose-limiting myelosuppression, typically presenting as severe leucopenia and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Gastrointestinal Toxicity:** Severe nausea and vomiting are common clinical hurdles during therapy.
*   **Reproductive Toxicity:** It carries a high risk of inducing permanent sterility, particularly in males.
*   **Oncogenic Potential:** Due to its severe DNA-damaging capabilities, it holds a high mutagenic and carcinogenic potential, significantly increasing the risk of secondary malignancies such as acute leukemia (it is considered highly leukemogenic).

#### Summary Profile

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Methylhydrazine derivative (atypical alkylating agent) |
| **Target** | DNA (monofunctional methylation and depolymerization) |
| **Primary Indications** | Hodgkin lymphoma, malignant gliomas |
| **Metabolism** | Requires hepatic activation via cytochrome P450 |
| **Notable Interactions** | Alcohol (disulfiram-like reaction), Tyramine/sympathomimetics (due to MAOI activity) |

#### Mnemonic
To easily recall the key side effects and characteristics of **PROCARBAZINE**:
*   **P** - **P**rocarbazine
*   **R** - **R**equires activation (hepatic)
*   **O** - **O**ncology uses: Hodgkin lymphoma & gliomas
*   **C** - **C**hromosomal damage
*   **A** - **A**lcohol intolerance (Disulfiram-like reaction)
*   **R** - **R**esistance via MGMT
*   **B** - **B**one marrow suppression (leucopenia/thrombocytopenia)
*   **A** - **A**typical alkylator (methylator)
*   **Z** - **Z**aps MAO (weak MAOI)
*   **I** - **I**nfertility (sterility in males)
*   **N** - **N**ausea & Vomiting
*   **E** - **E**xtra cancer risk (carcinogenic/leukemogenic)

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
