---
status: pending
tags: []
subject: Pharmacology
topic: Antirheumatic Drugs
up: 187
---

# Classification of Disease-Modifying Antirheumatic Drugs

> [!warning] Diagram Alert
> Flowchart depicting the classification of DMARDs into Traditional Small Molecules, Targeted Synthetic (JAK inhibitors), and Biological Agents (TNF-alpha blockers, IL-1 antagonists, IL-6 antagonists, and Anti-CD20 antibodies)

Disease-Modifying Antirheumatic Drugs (DMARDs) are the cornerstone of therapy for [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] and other autoimmune joint disorders. Unlike nonsteroidal anti-inflammatory drugs that only reduce symptoms, DMARDs aim to suppress the underlying disease process, delay joint damage, and prevent deformity. 

They are broadly classified into **Traditional (Small Molecule) DMARDs**, **Targeted Synthetic DMARDs**, and **Biologic DMARDs**.

### 1. Traditional Small Molecule DMARDs (Synthetic DMARDs)
These are standard, chemically synthesized agents that represent the first line of treatment for rheumatoid arthritis. [[Methotrexate]] is considered the anchor drug and the drug of first choice for initial therapy.

| Drug Name | Mechanism of Action / Drug Class | Clinical Pearls |
| :--- | :--- | :--- |
| **Methotrexate** | Antifolate / Dihydrofolate reductase inhibitor | The primary anchor drug for rheumatoid arthritis; standard first-choice agent. |
| **Leflunomide** | Pyrimidine synthase inhibitor | Often used as an alternative to or in combination with Methotrexate. |
| **Hydroxychloroquine** | Antimalarial agent | Well tolerated; used in mild disease or combined with other DMARDs. |
| **[[Sulfasalazine]]** | Salicylate derivative | Can cause oligospermia as an adverse effect. |
| **[[Minocycline]]** | 5-Lipoxygenase inhibitor / Tetracycline antibiotic | Possesses both anti-inflammatory and antimicrobial properties. |
| **[[Azathioprine]]** | Purine synthase inhibitor | Immunosuppressant used in refractory cases. |
| **[[Cyclosporine]]** | Calcineurin inhibitor | Inhibits T-cell activation. |
| **[[Cyclophosphamide]]** | Alkylating agent | Potent immunosuppressant reserved for severe systemic disease. |
| **[[D-penicillamine]]** | Chelating agent | Historical DMARD, less commonly used today due to toxicity. |
| **Auranofin** / **Gold compounds** | Gold compound | Rarely used today due to adverse effects and better alternatives. |

> **Mnemonic for highly used Traditional DMARDs:** 
> **M**any **H**appy **S**tudents **L**earn
> * **M** = **Methotrexate**
> * **H** = **Hydroxychloroquine**
> * **S** = **Sulfasalazine**
> * **L** = **Leflunomide**

### 2. Targeted Synthetic DMARDs (JAK Inhibitors)
These are newer, orally administered small molecules that specifically target intracellular signaling pathways—principally the Janus kinase (JAK) pathway, which mediates cytokine signaling.

*   **Tofacitinib**: Janus kinase inhibitor.
*   **Baricitinib**: Janus kinase inhibitor.
*   **Upadacitinib**: Janus kinase inhibitor.

### 3. Biologic DMARDs (bDMARDs)
Biologic DMARDs are large-molecule agents (such as [[monoclonal antibodies]] or receptor constructs) produced by recombinant DNA technology. They specifically target pro-inflammatory cytokines or cell-surface markers that drive the autoimmune process.

#### A. Tumor Necrosis Factor-alpha (TNF-α) Inhibitors
These agents block the action of TNF-α, a major inflammatory cytokine in joint pathology.
*   **[[Etanercept]]**: A receptor fusion protein that causes TNF-alpha blockade.
*   **[[Adalimumab]]**: Anti-TNF-α monoclonal antibody.
*   **Golimumab**: Anti-TNF-α monoclonal antibody.
*   **[[Infliximab]]**: Chimeric anti-TNF-α monoclonal antibody.
*   **Certolizumab**: PEGylated anti-TNF-α monoclonal antibody.

> **Mnemonic for TNF-α Inhibitors:**
> **C**ats **E**at **A**pples **G**reedily **I**nside
> * **C** = **Certolizumab**
> * **E** = **Etanercept**
> * **A** = **Adalimumab**
> * **G** = **Golimumab**
> * **I** = **Infliximab**

#### B. Interleukin-1 ([[Cytokines|IL-1]]) Receptor Antagonists
*   **Anakinra**: Blocks the biologic activity of IL-1 by competitively inhibiting binding to its receptor.

#### C. Interleukin-6 (IL-6) Receptor Antagonists
*   **Tocilizumab**: Monoclonal antibody against the IL-6 receptor.
*   **Sarilumab**: Monoclonal antibody against the IL-6 receptor.

#### D. Anti-CD20 Antibodies (B-Cell Depleting Agents)
*   **[[Rituximab]]**: Chimeric monoclonal antibody that targets the CD20 surface antigen on B lymphocytes, leading to B-cell depletion.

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
