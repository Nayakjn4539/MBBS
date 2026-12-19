---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1262
---

# Fludarabine

Fludarabine is a highly effective purine nucleotide analog and antimetabolite widely utilized in modern cancer chemotherapy regimens. It acts as an S-phase specific cytotoxic drug that profoundly disrupts nucleic acid synthesis and promotes tumour cell apoptosis. 

#### Chemistry and Pharmacokinetics
* **Nature of Drug:** Fludarabine is administered as a prodrug (the 5â€²-phosphate of 2-fluoroadenine arabinoside).
* **Activation Pathway:** 
  1. The phosphate group is rapidly cleaved in the [[Blood|blood plasma]] to form the circulating metabolite **2-F-araA**.
  2. 2-F-araA is actively taken up by target [[Molecualr Basis of Cancer|cancer cells]].
  3. Inside the cell, it is re-phosphorylated by the enzyme deoxycytidine kinase to its active triphosphate derivative.
* **Route of Administration:** It is predominantly administered via intravenous infusion. It is generally avoided via the oral route because intestinal bacteria can split the sugar moiety from the drug, yielding fluoroadenine, a highly toxic metabolite. *(Note: While primarily given IV, oral formulations are approved and occasionally utilized in specific settings)*.
* **Excretion:** Requires strict dose reduction in patients with renal impairment based on the reduction in creatinine clearance.

> [!warning] Diagram Alert
> flowchart showing the activation pathway of fludarabine from its prodrug form in the plasma to its active triphosphate form inside the cancer cell

#### Mechanism of Action
Fludarabine exerts its cytotoxic effects through multiple intracellular mechanisms, conferring strong activity even against slow-growing, indolent neoplasms.
1. **Enzyme Inhibition:** The active triphosphate form competitively inhibits [[DNA polymerase]] and ribonucleotide reductase, halting [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]].
2. **Chain Termination:** The drug gets directly incorporated into [[DNA]] and RNA, producing dysfunctional genetic material. 
3. **Inhibition of DNA Repair:** Fludarabine potently blocks the repair of double-strand DNA breaks and interstrand cross-links. 
4. **Apoptosis:** It actively promotes tumour cell apoptosis through multiple internal pathways.

*Synergy Note:* Because Fludarabine blocks DNA repair, it shows profound synergy when combined with [[alkylating agents]] (which induce DNA breaks).

#### Therapeutic Indications
Fludarabine is a cornerstone therapy for several hematological malignancies:
* **[[Chronic Lymphocytic Leukemia]] (CLL):** Yields overall response rates of roughly 80%. It is highly active alone or heavily utilized in the **FCR regimen** (Fludarabine, [[Cyclophosphamide]], and [[Rituximab]]).
* **[[Non-Hodgkin Lymphoma]] (NHL):** Particularly effective for indolent and follicular B-cell lymphomas that are refractory to standard therapies.
* **[[Hairy Cell Leukemia]]:** Used as a highly effective therapeutic option.
* **Allogeneic bone marrow transplantation:** Increasingly employed as a potent immunosuppressive agent in nonmyeloablative conditioning regimens.

| Feature | Details |
| :--- | :--- |
| **Standard Dosing** | 25 mg/mÂ² [[Normal maintenance fluid and electrolyte requirements\|body surface area]] daily for 5 days via intravenous infusion; repeated every 28 days. |
| **Cell Cycle Phase** | S-phase. |

#### Adverse Effects
Because of its profound effects on cellular division and the immune system, it carries significant toxicities:
* **Myelosuppression:** Severe, dose-limiting bone marrow depression.
* **[[HIV  AIDS|Opportunistic Infections]]:** Fludarabine is a potent suppressant of [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]] (CMI), making patients highly susceptible to severe infections.
* **Infusion Reactions:** Post-injection symptoms frequently include chills, [[fever]], myalgia, arthralgia, and vomiting.

#### Mechanisms of Drug Resistance
Cancer cells can develop resistance to Fludarabine through several adaptive mechanisms:
1. **Reduced Cellular Uptake:** Decreased transport of 2-F-araA into the target cells.
2. **Enzyme Deficiency:** Lack or downregulation of deoxycytidine kinase, preventing the drug from reaching its active triphosphate state.
3. **Target Alteration:** Decreased affinity of the target DNA polymerase for the active drug metabolite.

***

*Mnemonic to remember Fludarabine's Indications:*
**F**ludarabine **C**ures **H**ematological **L**ymphomas
* **F**ollicular lymphoma
* **C**LL (Chronic Lymphocytic Leukemia)
* **H**airy Cell Leukemia
* **L**ow-grade (indolent) Non-Hodgkin Lymphomas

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
