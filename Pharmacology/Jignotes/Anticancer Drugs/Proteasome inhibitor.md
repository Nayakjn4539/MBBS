---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1311
---

# Proteasome inhibitor

### Proteasome Inhibitors

Proteasome inhibitors are a targeted class of antineoplastic agents that serve as a critical backbone therapy primarily for the treatment of [[multiple myeloma]].

#### Mechanism of Action
Malignant cells heavily depend on the suppression of apoptotic pathways to survive and proliferate. Proteasome inhibitors selectively target this cellular machinery:
*   **Target Binding:** These agents bind specifically to the **Î²5 subunit** of the 20S core within the 26S proteasome complex, inhibiting its chymotrypsin-like activity.
*   **Pathophysiology of the Proteasome:** Normally, the proteasome degrades damaged or unnecessary proteins, including IÎºB (the inhibitor of NF-ÎºB). Under cellular stress, IÎºB is ubiquitinated and degraded, allowing the transcription factor NF-ÎºB to enter the nucleus and activate survival and proliferation genes (e.g., cyclin D1, BCL-2).
*   **Effect of Inhibition:** By blocking the 26S proteasome, the degradation of pro-apoptotic factors and IÎºB is prevented. The stabilization of IÎºB retains NF-ÎºB in the cytosol, downregulating survival responses and aggressively promoting [[apoptosis]] (programmed cell death) in the malignant cells.

> [!warning] Diagram Alert
> flowchart showing the inhibition of 26S proteasome preventing IkB degradation resulting in cytosolic retention of NF-kB and subsequent apoptosis of malignant cells

#### Specific Agents and Administration
The class includes three primary agents, each with specific routes of administration and clinical characteristics:

| Drug | Route of Administration | Key Clinical Notes |
| :--- | :--- | :--- |
| **[[Bortezomib]]** | Subcutaneous (SC) or Intravenous (IV) | First-generation agent. The **SC route is highly preferred** over IV administration because it is associated with a significantly lower incidence of [[Inherited Peripheral Neuropathy\|peripheral neuropathy]]. |
| **Carfilzomib** | Intravenous (IV) | Second-generation agent. Associated strongly with myelosuppression, fatigue, and [[fever]]. |
| **Ixazomib** | Oral (PO) | Second-generation agent. Offers the convenience of oral dosing and carries an adverse effect profile similar to Bortezomib. |

#### Therapeutic Indications
*   **Multiple Myeloma**: All three agents are cornerstone therapies for this plasma cell malignancy.

#### Adverse Effects and Toxicities
The toxicity profile is distinct and requires careful patient monitoring:
*   **Peripheral Neuropathy**: A very common and often dose-limiting toxicity, particularly with IV Bortezomib. 
*   **Herpes Zoster Reactivation**: Proteasome inhibition carries a significant risk of reactivating the [[varicella-zoster virus]]. **Crucial clinical step:** All patients receiving these therapies must be prescribed concurrent antiviral prophylaxis (e.g., [[Acyclovir]]).
*   **Myelosuppression**: Can lead to clinically significant cytopenias.
*   **Gastrointestinal Disturbances**: Includes [[Epidemiology & control of acute diarrheal disease|diarrhea]], nausea, and vomiting.
*   **Systemic Symptoms**: Profound fatigue and fever.

#### Mnemonic for Proteasome Inhibitors
To remember the key high-yield facts for exams, remember **"PRO"**:
*   **P**eripheral neuropathy (use SC route to decrease risk)
*   **R**eactivation of Zoster (always give Acyclovir prophylaxis)
*   **O**nly Myeloma (primary use is Multiple Myeloma)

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
