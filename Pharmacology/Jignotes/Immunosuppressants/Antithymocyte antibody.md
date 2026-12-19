---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1338
---

# Antithymocyte antibody

### Antithymocyte Globulin (ATG) Overview

Antithymocyte globulin (ATG) refers to a mixture of [[polyclonal antibodies]] utilized as potent immunosuppressive agents. They are manufactured by immunizing animals (typically rabbits or horses) with human lymphoid cells, leading to the production of antisera against human [[T lymphocytes]]. Because they are polyclonal, they are relatively inexpensive to produce but are highly variable and less specific than [[monoclonal antibodies]].

### Mechanism of Action

*   **Direct Cytotoxicity:** ATG contains cytotoxic antibodies that bind to a wide array of surface molecules on human T lymphocytes, specifically CD2, CD3, CD4, CD8, CD11a, CD18, CD25, CD44, CD45, as well as HLA class I and II molecules.
*   **Lymphocyte Depletion:** It aggressively depletes circulating lymphocytes via direct cytotoxicity, which is mediated by both complement-dependent cytotoxicity and cell-mediated cytotoxicity.
*   **Functional Blockade:** Even without destroying the cells, ATG physically blocks lymphocyte function by binding to cell surface molecules that are critically involved in the regulation of immune cell function.

> [!warning] Diagram Alert
> visual representation of antithymocyte globulin binding to multiple cd markers on a t lymphocyte leading to complement and cell mediated cytotoxicity

### Therapeutic Uses

1.  **Acute Renal Transplant Rejection:** FDA-approved for the treatment and prophylaxis of acute renal transplant rejection, usually in combination with other immunosuppressive agents.
2.  **[[Aplastic Anemia]]:** Officially indicated for the treatment of this bone marrow failure syndrome.
3.  **Induction Immunosuppression:** Widely utilized off-label for induction therapy during [[organ transplantation]] to prevent early rejection (though specific brands like Thymoglobulin and Atgam are not officially registered for this specific indication).
4.  **Delayed Graft Function:** Frequently administered to renal transplant patients who develop delayed graft function. This strategy delays the early introduction of nephrotoxic calcineurin inhibitors, facilitating better recovery from ischemic reperfusion injury.

### Preparations and Dosing

The two primary preparations of antithymocyte antibodies are **Thymoglobulin** and **Atgam**. 

| Preparation | Source Animal | Recommended Dosage for Acute Renal Rejection | Clinical Notes |
| :--- | :--- | :--- | :--- |
| **Thymoglobulin** | Rabbit | 1.5 mg/kg per day for 7 to 14 days | Administered over 4-6 hours; mean T-cell counts fall rapidly by day 2 of therapy. |
| **Atgam** | Horse | 10 to 15 mg/kg per day for 14 days | Administered via slow infusion; requires a significantly higher mg/kg dose compared to the rabbit-derived ATG. |

### Adverse Effects and Toxicity

Because these are xenogeneic proteins (derived from a foreign species), they are highly immunogenic and can trigger significant systemic reactions:
*   **Infusion Reactions:** [[Fever]], chills, and potential for profound [[Postural Hypotension|hypotension]].
*   **Immunological Reactions:** Serum sickness, [[glomerulonephritis]], and rarely [[anaphylaxis]].
*   **Hematological Toxicities:** [[Leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]] due to direct antibody binding to other blood components or myelosuppression.
*   **Long-term Risks:** Increased risk of opportunistic [[Hospital Infection Control|infection]] and malignancy, particularly when combined with multiple other immunosuppressants.

*Mnemonic to remember ATG side effects:* **SICK-FLAT**
*   **S** - Serum sickness
*   **I** - Infection (increased risk)
*   **C** - Chills
*   **K** - Kidney damage (Glomerulonephritis)
*   **F** - Fever
*   **L** - Leukopenia
*   **A** - Anaphylaxis (rare)
*   **T** - Thrombocytopenia

### Prevention of Adverse Reactions

To mitigate the intense infusion and immunological reactions, specific clinical protocols must be strictly followed:
*   **Premedication:** Patients should be premedicated with [[Topical and Systemic Corticosteroids|corticosteroids]], [[acetaminophen]], or an antihistamine before the infusion begins.
*   **Administration Route:** Must be given by a slow intravenous infusion (spanning 4-6 hours) exclusively into a large-diameter vessel (central line preferred) to minimize both local vascular and systemic reactions.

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
