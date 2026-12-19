---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1280
---

# Topoisomerase-1 Inhibitors

Topoisomerase-1 inhibitors are a crucial class of antineoplastic agents (anticancer drugs) that target the structural integrity of DNA during cellular replication. They are cell cycle specific, acting primarily during the S-phase.

#### Mechanism of Action
*   **Normal Function:** Topoisomerase I is an enzyme that reduces torsional stress (positive supercoiling) ahead of the replication fork by inducing reversible single-strand breaks (nicks) in the DNA double helix, allowing the DNA to uncoil, and then resealing the nick.
*   **Drug Inhibition:** Topoisomerase-1 inhibitors bind to the DNA-topoisomerase I complex and prevent the religation (sealing) of the single-strand break. 
*   **Cell Death:** The collision of the advancing DNA replication fork with this cleaved complex leads to irreversible double-strand DNA breaks, ultimately triggering [[apoptosis]] (programmed cell death).

> [!warning] Diagram Alert
> normal catalytic cycle of topoisomerase I versus the formation of a persistent cleavable complex in the presence of topoisomerase-1 inhibitors leading to irreversible double-strand DNA breaks

#### Key Drugs and Clinical Indications

| Drug Name | Route of Administration | Major Clinical Uses | Key Features & Notes |
| :--- | :--- | :--- | :--- |
| **[[Irinotecan]]** | IV | [[Colorectal cancer]], Pancreatic cancer, [[Gastric cancer]] | Forms the backbone of the **FOLFIRINOX** regimen (along with folinic acid, 5-fluorouracil, and oxaliplatin) for gastrointestinal tumors. |
| **[[Topotecan]]** | IV, PO | Advanced [[ovarian cancer]], [[Carcinoma of Cervix\|cervical cancer]], small cell lung cancer | Good penetration; renal excretion is prominent. |

#### Pharmacokinetics and Metabolism 
The metabolism of irinotecan is highly complex and a high-yield topic for understanding its unique toxicity profile:
*   **Prodrug Activation:** Irinotecan is a prodrug that is converted in the liver to its highly active metabolite, **SN-38**. 
*   **Inactivation:** SN-38 is subsequently inactivated via glucuronidation by the hepatic enzyme **UGT1A1** to form inactive SN-38 glucuronide, which is excreted via [[bile]] into the intestine.
*   **Enterohepatic Recycling & Microbiome role:** In the gastrointestinal tract, bacterial **Î²-glucuronidase** produced by the gut microbiome cleaves the glucuronide off, reverting it back into the toxic SN-38. High local intestinal levels of SN-38 are responsible for severe mucosal damage and delayed [[Epidemiology & control of acute diarrheal disease|diarrhea]].

#### Adverse Effects and Management 

**1. Gastrointestinal Toxicity (Diarrhea)**
Diarrhea is the most notorious and dose-limiting toxicity, particularly associated with irinotecan. It presents in two distinct clinical phases:
*   **Acute Diarrhea (within 24 hours):** Caused by acute **acetylcholinesterase inhibition** by the parent drug, leading to a cholinergic syndrome (diarrhea, sweating, flushing, excessive salivation). 
    *   *Treatment:* Readily managed with **[[atropine]]**.
*   **Delayed Diarrhea (after 24 hours):** A life-threatening, secretory and exudative diarrhea caused by direct mucosal toxicity from the active metabolite SN-38 reactivated by gut bacteria. 
    *   *Treatment:* Requires aggressive fluid resuscitation and high-dose **[[loperamide]]**.

> **Mnemonic:** 
> **I-run-to-the-can** = **Irinotecan** causes severe, life-threatening diarrhea.

**2. Myelosuppression**
*   Neutropenia and leukopenia are extremely common and can be dose-limiting. 
*   Patients with genetic polymorphisms resulting in deficient UGT1A1 activity (e.g., Gilbert syndrome) are at a significantly higher risk for life-threatening [[neutropenia]] and diarrhea due to their inability to effectively clear SN-38.

**3. Other Common Effects**
*   Nausea and vomiting.
*   [[Alopecia Areata|Alopecia]] (hair loss).
*   Hypotension.

#### Drug Interactions
*   **CYP3A4 Substrates:** Both irinotecan and topotecan are metabolized to varying degrees by cytochrome P450 3A4. Co-administration with strong CYP3A4 inducers (e.g., [[phenytoin]], [[rifampin]], [[carbamazepine]]) will decrease drug efficacy by accelerating clearance. 
*   Co-administration with CYP3A4 inhibitors (e.g., [[ketoconazole]], [[clarithromycin]]) increases the risk of severe toxicity.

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
