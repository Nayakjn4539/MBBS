---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1333
---
### IL-2 Receptor Antagonists

**Overview & Mechanism of Action**
*   IL-2 receptor antagonists are a class of targeted immunosuppressants utilized primarily as biological agents for induction therapy to prevent [[organ transplant rejection]]. 
*   **Target site:** They specifically bind to the alpha chain, also known as CD25, of the IL-2 receptor (IL-2R) complex located on the surface of activated [[T lymphocytes]].
*   **Pharmacodynamic action:** By binding directly to CD25, these [[monoclonal antibodies]] competitively block the endogenous cytokine interleukin-2 (IL-2) from interacting with its receptor.
*   **Non-depleting nature:** Unlike other biological immunosuppressants (such as antithymocyte globulin or muromonab-CD3), IL-2 receptor antagonists do *not* actively deplete T lymphocytes from the circulation. Instead, they work by blocking IL-2-mediated T-cell activation and halting subsequent cellular proliferation.

> [!warning] Diagram Alert
> mechanism of action of IL-2 receptor antagonists blocking CD25 on the surface of activated T lymphocytes, preventing interleukin-2 binding and subsequent T-cell proliferation

**Key Drugs in this Class**
There are two primary monoclonal antibodies that function as IL-2 receptor antagonists:
1.  **[[Basiliximab]]**: A chimeric (mouse-human) monoclonal antibody.
2.  **[[Daclizumab]]**: A humanized monoclonal antibody.

*Mnemonic to remember the drugs:*
**B**asic **D**efense **25**: **B**asiliximab and **D**aclizumab block **CD25**.

### Clinical Indications
*   **[[Organ Transplantation]]**: These agents are widely used for the prophylaxis of acute organ rejection in patients receiving *de novo* transplants, such as renal transplantation. 
    *   They are typically administered as an upfront induction therapy in a combination immunosuppressive regimen alongside baseline maintenance drugs like calcineurin inhibitors (e.g., [[cyclosporine]] or [[tacrolimus]]) and [[Topical and Systemic Corticosteroids|corticosteroids]].
*   **[[Multiple Sclerosis]] (MS)**: Daclizumab has also been indicated for the disease-modifying treatment of relapsing forms of multiple sclerosis.

### Pharmacological Profile 

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Monoclonal antibodies acting as biological immune modulators |
| **Receptor Target** | CD25 (the alpha subunit of the IL-2 receptor complex) |
| **Cellular Effect** | Non-depleting; strictly prevents T-cell activation and proliferation |
| **Clinical Role** | Induction therapy in transplantation; management of multiple sclerosis |

### Adverse Effects and Toxicities
Because these drugs are highly specific to activated T lymphocytes expressing CD25, they generally exhibit a favorable side effect profile compared to broadly depleting agents. However, key adverse effects include:
*   **[[HIV  AIDS|Opportunistic Infections]]**: Due to the suppression of cell-mediated immunity, treated patients are at a higher risk of developing severe bacterial infections, viral infections, or fungal infections.
*   **Hypersensitivity**: As with any monoclonal antibody or therapeutic protein, hypersensitivity reactions, including rare but severe cases of [[anaphylaxis]], can occur upon administration.
*   **Specific toxicities for Daclizumab**: When utilized in the management of multiple sclerosis, daclizumab has been associated with significant toxicities, notably an increased risk of serious infections and potentially severe autoimmune disorders. 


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
