---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1337
---
# Polyclonal Antibodies

### Preparation and Characteristics

Polyclonal antibodies are potent immunosuppressants primarily used in transplant medicine and specific autoimmune conditions. 
*   **Production:** They are manufactured by immunizing animals (typically rabbits or horses) with human lymphoid cells. The animal's immune system produces a wide array of antibodies against various human immune markers, which are then harvested and purified.
*   **Properties:** Compared to [[monoclonal antibodies]], polyclonal preparations are relatively inexpensive to produce but exhibit greater variability and are less specific in their cellular targeting.

| Feature | Description |
| :--- | :--- |
| **Origin** | Xenogeneic (derived from horses or rabbits) |
| **Target Specificity** | Broad/Variable (targets multiple surface antigens) |
| **Cost of Production** | Relatively inexpensive |
| **Primary Agents** | Antithymocyte globulin (ATG), Antilymphocyte globulin (ALG) |

> [!warning] Diagram Alert
> Flowchart illustrating the immunization of a rabbit/horse with human lymphoid cells, harvesting of the resulting serum, and the final purification of polyclonal antithymocyte globulins.

### Mechanism of Action

The most commonly utilized agents in this class are antithymocyte globulin (ATG) and antilymphocyte globulin (ALG). They exert profound immunosuppression through multiple pathways:

1.  **Direct Binding:** The preparations contain cytotoxic antibodies that bind indiscriminately to multiple T lymphocyte surface molecules, including CD2, CD3, CD4, CD8, CD11a, CD18, CD25, CD44, CD45, and HLA class I and II molecules.
2.  **Lymphocyte Depletion:** Once bound, they cause rapid depletion of circulating lymphocytes via direct complement-mediated cytotoxicity and cell-mediated cytotoxicity.
3.  **Functional Blockade:** By coating these surface molecules, the antibodies block the physiological functions necessary for proper lymphocyte regulation and activation.

### Therapeutic Uses

Polyclonal antibodies are considered highly potent induction agents and are deployed in several critical clinical scenarios:

*   **Transplant Induction Therapy:** Primarily used for induction immunosuppression to prevent acute rejection in solid organ transplants (e.g., renal transplant).
*   **Delayed Graft Function:** In renal transplant patients experiencing delayed graft function, ATG is often administered early to delay the initiation of nephrotoxic calcineurin inhibitors.
*   **Acute Rejection:** Used for the active treatment of acute renal transplant rejection when steroid-resistant.
*   **[[Haematopoetic Stem cell transplantation|Bone Marrow Transplantation]]:** Used to condition patients prior to receiving bone marrow grafts.
*   **Hematologic Disorders:** Approved for the treatment of severe [[aplastic anemia]].

### Adverse Effects and Toxicities

Because these drugs consist of xenogeneic proteins (foreign animal proteins), they are highly immunogenic and can trigger intense systemic reactions.

*   **Infusion-related reactions:** Extremely common due to massive cytokine release. Symptoms include chills, fever, [[Postural Hypotension|hypotension]], and occasionally [[Hemodynamic Pulmonary Edema\|pulmonary edema]].
*   **Local Reactions:** Pain at the injection site is frequently reported.
*   **Hematological Toxicity:** The broad cytotoxic nature of the antibodies frequently leads to [[leukopenia]] and [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Immune Complex Pathologies:** Development of serum sickness and [[glomerulonephritis]] can occur; severe [[anaphylaxis]] is rare but possible.
*   **Long-term Immunosuppression Risks:** Profound lymphocyte depletion significantly increases the patient's susceptibility to opportunistic infections and [[Xeroderma Pigmentosum#Malignancies|malignancies]].

### Clinical Management and Administration

To mitigate the severe infusion reactions and toxicities, specific clinical protocols must be followed:

1.  **Premedication:** Patients should receive a prophylactic regimen 30 minutes prior to the infusion. This must include [[acetaminophen]], an antihistamine (such as [[diphenhydramine]]), and [[Topical and Systemic Corticosteroids|corticosteroids]].
2.  **Administration Technique:** The antiserum must be administered via a slow intravenous infusion (typically spread over 4 to 6 hours) into a large-diameter vessel (central line preferred) to minimize local and systemic reactions.

---
### Mnemonic
To remember the major side effects of **ATG** (Antithymocyte globulin), remember **"CHILLS"**:
*   **C**ytokine release (fever, chills, pulmonary edema)
*   **H**ematologic (leukopenia, thrombocytopenia)
*   **I**nfections (increased risk)
*   **L**ocal pain (at the injection site)
*   **L**ymphoma/Malignancy (long-term risk)
*   **S**erum sickness & Shock (anaphylaxis)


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
