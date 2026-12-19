---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Alzheimers Disease
up: 446
---

# Antiamylod antibodies for Alzheimer Disease

### Overview and Rationale

Anti-amyloid antibodies represent a newer class of disease-modifying therapies for the treatment of [[Alzheimer's disease]]. Unlike traditional symptomatic treatments (such as acetylcholinesterase inhibitors and memantine), these [[monoclonal antibodies]] are designed to directly target and clear the pathological amyloid plaques from the brain. 

Therapy is strictly indicated for patients who have an established diagnosis of Alzheimer's disease with MRI-confirmed $\beta$-amyloid deposition in the brain.

### Pathophysiology Context

To understand the mechanism of these drugs, it is essential to review the formation of amyloid plaques:
*   **Amyloid Precursor Protein (APP):** A normal neuronal membrane protein.
*   **Cleavage:** APP is aberrantly cleaved by $\beta$-secretase and $\gamma$-secretase, producing insoluble fragments, particularly the highly amyloidogenic A$\beta$42 peptide.
*   **Aggregation:** These peptides misfold and clump together into oligomers, protofibrils, and fibrils, ultimately forming the neurotoxic amyloid plaques that are a hallmark of Alzheimer's disease.

> [!warning] Diagram Alert
> flowchart illustrating the cleavage of amyloid precursor protein by secretases into amyloid beta peptides, subsequent aggregation into protofibrils and fibrils, and the specific blocking sites of aducanumab and lecanemab

### Specific Anti-Amyloid Agents

These agents are intravenously delivered anti-A$\beta$ antibodies that target varying structural forms of the amyloid beta protein. 

| Drug Name | Target / Mechanism | Key Characteristics |
| :--- | :--- | :--- |
| **Aducanumab** | Blocks fibrils. | A human IgG1 monoclonal antibody. It successfully reduces amyloid plaques, though its overall clinical efficacy remains uncertain/controversial. |
| **Lecanemab** | Blocks protofibrils. | Specifically binds to the soluble intermediate species before they mature into larger plaques. |
| **Donanemab** | Amyloid beta protein. | Another monoclonal antibody developed to clear amyloid aggregates. |

*Mnemonic to remember the Anti-Amyloid Antibodies:*
**A**myloid **L**esions **D**ecrease!
*   **A** - Aducanumab
*   **L** - Lecanemab
*   **D** - Donanemab

### Administration and Monitoring

*   **Route:** Administered via monthly intravenous infusion.
*   **Combination Therapy:** They can be used in combination with other standard Alzheimer's treatments.
*   **Adverse Effects:** The most critical toxicity associated with this drug class is **Amyloid-Related Imaging Abnormality (ARIA)**. 
*   **Monitoring Requirements:** Due to the risk of ARIA (which can manifest as edema or microhemorrhages in the brain), mandatory routine monitoring via [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI) is required throughout the course of treatment.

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
