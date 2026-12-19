---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1237
---

# Melphalan

### Classification and Chemistry
* **Class**: Anticancer drug belonging to the [[Alkylating agents]] class.
* **Subclass**: [[Nitrogen mustards]].
* **Chemical Nature**: It is a phenylalanine derivative of nitrogen mustard. 

### Mechanism of Action
* **Primary Action**: Acts as a bifunctional alkylating agent.
* **Target**: Covalently modifies [[DNA]] by causing **intrastrand cross-linking**.
* **Result**: Inhibits [[DNA Replication|DNA synthesis]] and cell division, leading to tumor cell death. 
* *Note*: Like all alkylating agents, its mechanism is highly cytotoxic, mutagenic, and carcinogenic.

> [!warning] Diagram Alert
> flowchart showing the intracellular activation of nitrogen mustards and subsequent bifunctional alkylation and cross-linking of dna strands

### Pharmacokinetics (ADME)
* **Routes of Administration**: Can be administered via **oral** or **intravenous (IV)** routes.
* **Absorption**: Oral absorption is highly erratic. Plasma concentrations differ significantly from patient to patient due to wide variations in [[Phosphorus#Intestinal Absorption|intestinal absorption]] and [[Cellular Metabolism|metabolism]].
* **Dosing Adjustment**: Because of this pharmacokinetic variability, the dose must be carefully tailored and titrated by closely monitoring the patient's platelet count and white blood cell count.

### Therapeutic Uses
* The primary clinical indication for Melphalan is the treatment of **[[multiple myeloma]]**.

### Adverse Effects and Toxicity
As a potent alkylating agent, Melphalan attacks rapidly dividing cells indiscriminately, leading to several characteristic toxicities:
* **Myelosuppression**: A dose-limiting toxicity. Requires strict tracking of blood counts to prevent severe cytopenias.
* **Leukemogenesis**: It is highly mutagenic. Melphalan carries one of the highest risks (up to 5%) among all alkylating agents for inducing secondary malignancies such as acute leukemia (along with procarbazine and nitrosoureas).
* **[[Immunosuppression]]**: Depresses host immune defenses.
* **Mucocutaneous Toxicity**: Damage to rapidly dividing mucosal cells and hair follicles causes oral mucosal ulceration, intestinal denudation, and [[Alopecia Areata|alopecia]].
* **Reproductive Toxicity**: Can cause sterility and [[premature menopause]].
* **Pulmonary Toxicity**: Associated with a risk of delayed pulmonary fibrosis.

### Dosage Guidelines

| Route | Initial/Standard Dosage | Maintenance Dosage |
| :--- | :--- | :--- |
| **Oral / IV** | 10 mg/day | 2-4 mg/day |

### Mnemonic to Remember Melphalan

**M-E-L-P-H-A-L-A-N**
* **M** - **Multiple myeloma** (Primary indication)
* **E** - **Erratic absorption** (Oral bioavailability varies greatly from patient to patient)
* **L** - **Leukemogenesis** (High risk of secondary acute leukemia)
* **P** - **Phenylalanine derivative** (Chemical structure base)
* **H** - **Hematological monitoring** (Must watch white blood cell count and platelet count to adjust dosing)
* **A** - **Alkylating agent** (Drug class)
* **L** - **Links DNA** (Mechanism: intrastrand cross-linking)
* **A** - **Alopecia** (Common adverse effect)
* **N** - **Nitrogen mustard** (Specific subclass)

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
