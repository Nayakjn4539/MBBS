---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1243
---

# Carmustine

### Carmustine (BCNU)

**Drug Class:** Anticancer Drugs > [[Alkylating Agents]] > [[Nitrosoureas]].

#### Mechanism of Action
*   Carmustine functions as a bifunctional alkylating agent.
*   **DNA Alkylation:** The drug undergoes spontaneous, nonenzymatic degradation to generate a **2-chloroethyl diazonium ion**, which acts as a strong electrophile. This ion alkylates guanine, cytidine, and adenine bases, producing both interstrand and intrastrand cross-linking of [[DNA]]. 
*   **Protein Carbamoylation:** It simultaneously generates an isocyanate moiety that carbamoylates [[lysine]] residues on proteins, severely interfering with cellular protein function.
*   **Resistance:** Tumor resistance to carmustine is heavily mediated by the DNA repair enzyme **O6-methylguanine-DNA methyltransferase (MGMT)**, which removes the chloroethyl adduct from guanine in an irreversible "suicide" reaction. 

> [!warning] Diagram Alert
> Chemical generation of alkylating and carbamylating intermediates from carmustine, illustrating subsequent DNA cross-linking and protein carbamoylation

#### Pharmacokinetics and Administration
*   **Lipid Solubility:** Carmustine is highly lipophilic, allowing it to readily cross the **Blood-Brain Barrier**. This property makes it exceptionally useful for targeting central nervous system malignancies.
*   **Dosage & Route:** Standard systemic administration is via slow intravenous (IV) infusion at a dose of 150-200 mg/m2 every 6 weeks.
*   **Specialized Formulation:** The drug is also available as a biodegradable polymer implant (**carmustine wafer**), which is placed directly into the tumor bed as an adjunct to surgery for recurrent **glioblastoma multiforme**.

#### Therapeutic Uses
| Indication | Description |
| :--- | :--- |
| **Brain Tumors** | Highly effective for malignant gliomas (e.g., astrocytomas and glioblastoma multiforme) due to excellent CNS penetration. |
| **[[Lymphoma\|Lymphomas]]** | Integrated into combination chemotherapy regimens for [[Hodgkin lymphoma]] and [[non-Hodgkin lymphoma]]. |
| **High-Dose Therapy** | Occasionally utilized in high-dose ablative regimens that require subsequent **bone marrow reconstitution** or stem cell rescue. |

#### Adverse Effects and Toxicity
*   **Delayed Myelosuppression:** Causes profound and characteristically delayed bone marrow depression. Recovery of white blood cell and platelet counts typically takes 4 to 6 weeks after a single dose.
*   **Vesicant Properties:** Severe vascular damage and local tissue necrosis can occur during IV injection.
*   **Renal and Visceral Toxicity:** Long-term treatment with nitrosoureas is associated with cumulative renal damage, potential **[[Acute renal failure|renal failure]]**, and visceral fibrosis.
*   **Carcinogenic Potential:** Like other alkylating agents, carmustine is highly **mutagenic** and **carcinogenic**, increasing the risk of secondary malignancies such as acute leukemia.
*   **Gastrointestinal and CNS Effects:** Nausea and vomiting are very common, and direct CNS toxicities can occur.

#### Mnemonic to Remember Carmustine
**"CAR-MUST-IN"**
*   **CAR** drives past the blood-brain barrier (Highly **Lipophilic**, crosses the blood-brain barrier).
*   **MUST**ards (Related to nitrogen mustards / classified as Nitrosoureas).
*   **I**mplants (Available as **carmustine wafers** implanted locally in the brain).
*   **N**eurological tumors (Primary use is for malignant gliomas).
*   *Bonus:* The CAR gets stuck in delayed traffic (Notorious for **delayed myelosuppression**).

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
