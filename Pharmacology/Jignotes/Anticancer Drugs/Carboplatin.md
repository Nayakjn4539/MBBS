---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1252
---

# Carboplatin

Carboplatin is a second-generation platinum coordination complex that functions as an alkylating-like antineoplastic agent. It was developed as a less reactive alternative to [[cisplatin]], offering a much more favorable safety and toxicity profile while maintaining similar clinical utility. 

#### Mechanism of Action
*   **Target:** Like other platinum compounds, it directly targets intracellular [[DNA]].
*   **Action:** Once it enters the cell, it forms highly reactive platinum complexes that cause intrastrand cross-linking and interstrand cross-linking of adjacent guanine molecules on the DNA. 
*   **Result:** This structural modification leads to the local denaturation of the DNA double helix, inhibition of [[DNA Replication|DNA synthesis]], and ultimately causes [[apoptosis]] of the rapidly dividing cancer cells.

> [!warning] Diagram Alert
> mechanism of action of platinum coordination complexes showing dna cross linking

#### Pharmacokinetics
*   **Administration:** It is administered parenterally via intravenous infusion. 
*   **Distribution:** Carboplatin exhibits lesser plasma protein binding compared to cisplatin. 
*   **Elimination:** It is rapidly eliminated by the [[kidney]] with a relatively short plasma half-life (tÂ½) of 2 to 4 hours. A small fraction of the drug that binds to [[plasma proteins]] is excreted slowly over a period of days.

#### Clinical Indications
Carboplatin shares a similar broad-spectrum utility with cisplatin but is preferred in patients where minimizing renal, auditory, or neurological toxicity is a priority.
*   **Primary Indication:** Ovarian carcinoma of epithelial origin.
*   **Other Indications:** It has shown clinical promise and is utilized in the management of [[squamous cell carcinoma]] of the head and neck, small cell lung cancer, [[breast cancer]], and seminoma. It is also employed for testicular cancer, [[endometrial cancer]], and bladder cancer.

#### Dosage and Administration
*   **Standard Dosage:** 400 mg/m2.
*   **Route:** Intravenous infusion administered over 15 to 60 minutes.
*   **Cycle:** The dose is typically repeated only after a 4-week interval to allow for bone marrow recovery.

#### Adverse Effects & Toxicity Profile
Unlike cisplatin, which is notoriously harsh on the kidneys and nervous system, the toxicity profile of carboplatin shifts primarily toward the bone marrow. 
*   **Dose-Limiting Toxicity:** Myelosuppression is the most significant toxicity, predominantly manifesting as severe [[Drug Induced Thrombocytopenia|thrombocytopenia]] and, less frequently, as leucopenia.
*   **Reduced Toxicities:** It exhibits a much lower incidence of nephrotoxicity, [[ototoxicity]] (hearing loss), and neurotoxicity compared to cisplatin.
*   **Gastrointestinal:** Nausea and vomiting are milder, typically delayed, and infrequently severe enough to limit the dose.
*   **Other Effects:** May cause liver dysfunction and potential [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]].

#### Comparative Features: Carboplatin vs. Cisplatin
| Feature | Carboplatin | Cisplatin |
| :--- | :--- | :--- |
| **Generation & Reactivity** | Second-generation; less reactive | First-generation; highly reactive |
| **Dose-Limiting Toxicity** | Myelosuppression (especially thrombocytopenia) | Severe nephrotoxicity, intense nausea and vomiting |
| **Neuro/Ototoxicity** | Low incidence | High incidence |
| **Protein Binding** | Lesser plasma protein binding | Higher plasma protein binding |
| **Elimination** | Rapid renal clearance (tÂ½ 2-4 hours) | Requires vigorous hydration/diuresis to prevent renal failure |

#### Mnemonic for Carboplatin Features
Remember **CARBO**:
*   **C**ross-links DNA 
*   **A**llergies (hypersensitivity reactions)
*   **R**educed toxicity (less neuro/oto/nephro toxicity than cisplatin)
*   **B**one marrow suppression (myelosuppression, primarily thrombocytopenia)
*   **O**varian cancer (key primary indication)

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
