---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 3
---

# Micro-RNA

### Definition and Basic Structure
MicroRNAs (miRNAs) are evolutionarily conserved, endogenous, noncoding single-stranded RNA molecules. Structurally, they are very short, possessing a length of only 22 nucleotides. They belong to a distinct family of noncoding RNAs (ncRNAs) along with long noncoding RNAs (lncRNAs). 

### Normal Physiological Functions
Normally, miRNAs function as post-translational gene regulators. They play a pivotal role in modulating several core cellular processes to maintain homeostasis. 

*Mnemonic to remember the core functions of miRNAs:* Think of **PAD**
*   **P**roliferation of cells.
*   **A**poptosis and cell survival.
*   **D**ifferentiation of tissues.

Currently, more than 500 distinct miRNAs have been identified in the human genome.

> [!warning] Diagram Alert
> mechanism of post-translational gene regulation and mRNA silencing by micro-RNAs

### Pathological Roles
When dysregulated, microRNAs contribute significantly to the pathogenesis of various diseases, primarily [[Clinical Aspects of Neoplasia|neoplasia]] and viral infections.

#### 1. Role in Cancer (OncomiRs)
Evidence underscores the oncogenic role of miRNAs in both the initiation and progression of [[Molecualr Basis of Cancer|cancer]]. When implicated in carcinogenesis, they are specifically termed as oncogenic microRNAs, abbreviated as oncomiRs. In combination with other tumour-associated genes, oncomiRs can execute varying functions depending on their specific targets:
*   Act as a **tumour suppressor**.
*   Act as a **tumour promoter**.
*   Perform **pro-apoptotic** functions.

#### 2. Role in Viral Infections
Certain viruses exploit host or viral microRNAs to evade the immune system and establish latency. For instance, during [[herpes simplex virus]] ([[HSV Infection|HSV]]) infection, latency-associated viral RNA transcripts (LATs) serve as precursors for microRNAs. These microRNAs downregulate the expression of critical HSV lytic genes, facilitating the maintenance of a latent state within the sensory neurons.

### Important Examples of Micro-RNAs in Pathology

| Type of [[Micro-RNA\|MicroRNA]] | Specific Examples | Associated Pathology / Disease | Expression Status |
| :--- | :--- | :--- | :--- |
| Oncogenic microRNAs | miR-155, miR-200 | B-cell lymphoma | Overexpressed / Act as tumor promoters. |
| Tumour suppressor microRNAs | miR-15, miR-16 | [[Chronic lymphocytic leukemia]] ([[Chronic Lymphocytic Leukemia\|CLL]]) | Deleted or decreased expression. |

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
