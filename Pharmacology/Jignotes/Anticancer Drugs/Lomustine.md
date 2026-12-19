---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1244
---

# Lomustine

### Lomustine (CCNU)

Lomustine, also known as CCNU (1-(2-chloroethyl)-3-cyclohexyl-1-nitrosourea), is a highly lipophilic cell-cycle nonspecific antineoplastic drug. It belongs to the [[nitrosoureas]] subclass of [[alkylating agents]] and is particularly notable for its excellent penetration into the central nervous system.

#### Classification
*   **Drug Class:** Anticancer drugs / Chemotherapeutic agents
*   **Major Group:** Alkylating agents
*   **Subclass:** Nitrosoureas

#### Mechanism of Action
*   **DNA Cross-linking:** As a bifunctional alkylating agent, lomustine generates highly reactive alkylating and carbamylating moieties. 
*   These reactive intermediates form covalent bonds with [[DNA]] and [[Protein|proteins]], leading to intrastrand and interstrand DNA cross-linking.
*   This structural disruption interferes with [[DNA replication]] and RNA transcription, ultimately triggering [[apoptosis]] (cell death) in rapidly dividing cancer cells.
*   *Note:* Like other alkylating agents, its cytotoxic action follows first-order kinetics (the log-kill phenomenon) and it is highly mutagenic and carcinogenic.

> [!warning] Diagram Alert
> Schematic showing the generation of alkylating and carbamylating moieties from nitrosoureas and the subsequent intrastrand cross-linking of the DNA double helix

#### Pharmacokinetics
*   **Lipophilicity:** It is a highly lipid-soluble drug, which gives it a unique physiological advantage in oncology.
*   **Distribution:** Because of its high lipophilicity, it readily crosses the Blood-Brain Barrier (BBB) and achieves therapeutic concentrations in the [[cerebrospinal fluid]] (CSF) and brain tissue.
*   **Metabolism & Excretion:** It undergoes biotransformation, and its active and inactive metabolites are primarily excreted through the urine.

#### Clinical Uses
Because it effectively traverses the blood-brain barrier, lomustine is primarily indicated for CNS-involved malignancies:
*   Brain tumors (e.g., glioblastomas, astrocytomas)
*   Meningeal leukaemias
*   [[Hodgkin lymphoma]] and [[non-Hodgkin lymphoma]] (often used in combination regimens)
*   [[Malignant melanoma]] 

#### Dosage and Administration
*   **Route:** Administered via the **oral route** (capsule form).
*   **Standard Dose:** 100-130 mg/mÂ² of [[Normal maintenance fluid and electrolyte requirements|body surface area]] (BSA) given as a single oral dose.
*   **Dosing Interval:** Repeated only every **6 weeks**. The extended dosing interval is strictly necessary to allow recovery from its characteristic delayed myelosuppression.

#### Adverse Effects
*   **Delayed myelosuppression:** This is the most prominent and dose-limiting toxicity. Unlike most chemotherapeutics, bone marrow depression from nitrosoureas is characteristically delayed, taking approximately 4 to 6 weeks to develop and recover. It manifests primarily as [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Gastrointestinal Effects:** Severe nausea and vomiting are common shortly after administration.
*   **Organ Toxicity (Long-term):** Chronic use can lead to [[Acute renal failure|renal failure]] (nephrotoxicity) and visceral fibrosis (including pulmonary fibrosis).
*   **Neurological Effects:** Central nervous system disturbances can occasionally occur.
*   **Secondary Malignancies:** Being highly mutagenic, it carries a significant risk of inducing secondary cancers, such as acute leukemia.

#### Mnemonic for Lomustine (CCNU)
Remember the acronym **LOMUSTINE**:
*   **L**ipid soluble (highly)
*   **O**ral route of administration
*   **M**eningeal leukaemias and brain tumors
*   **U**rine excretion of metabolites
*   **S**ix weeks dosing interval 
*   **T**hrombocytopenia (delayed)
*   **I**nterstrand DNA cross-linking
*   **N**itrosourea class
*   **E**nters the blood-brain barrier easily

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
