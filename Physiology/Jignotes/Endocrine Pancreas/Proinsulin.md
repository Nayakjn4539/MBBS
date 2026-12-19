---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 921
---

# Proinsulin

### Synthesis and Processing of Proinsulin

Proinsulin is the major prohormone precursor to mature [[insulin]]. Its synthesis and subsequent cleavage are essential steps in the endocrine function of the [[beta cells]] located within the [[islets of Langerhans]] of the endocrine pancreas. 

*   **Transcription and Initial Translation:** The insulin gene is transcribed and translated on the [[ribosomes]] attached to the rough endoplasmic reticulum to form the initial precursor molecule, **preproinsulin**. This molecule has a molecular weight of approximately 11,500 and consists of 110 amino acids.
*   **Cleavage to Proinsulin:** Once inside the [[endoplasmic reticulum]], an N-terminal signal peptide is rapidly cleaved from the preproinsulin molecule. This process forms **proinsulin**, which has a molecular weight of approximately 9,000 and contains 86 amino acids. 
*   **Packaging and Transport:** Proinsulin undergoes physical folding to align its peptide chains, allowing disulfide bonds to form. It is then transported to the [[Golgi apparatus]], where it is packaged into secretory granules.
*   **Final Cleavage:** Within the maturing secretory granules, proinsulin is subjected to proteolytic cleavage by highly specific enzymes known as [[Prohormones#Prohormone Convertases|prohormone convertases]] (specifically PC1 and PC2). These enzymes sequentially cleave the central portion of the single-chain molecule.
*   **End Products:** The cleavage of proinsulin yields equimolar amounts of mature **insulin** (consisting of an A chain and a B chain linked by disulfide linkages) and the connecting segment known as **[[C-peptide]]**.

> [!warning] Diagram Alert
> flowchart showing the stepwise conversion of preproinsulin to proinsulin and finally to mature insulin and c-peptide within the beta cell organelles

### Structure of Proinsulin

Proinsulin is a single-chain polypeptide folded into a specific three-dimensional structure. It consists of three contiguous segments:
1.  **B chain:** Located at the amino-terminal end, which will become the B chain of mature insulin.
2.  **C-peptide (Connecting peptide):** A central amino acid sequence that links the A and B chains together, ensuring proper folding and alignment of the chains for disulfide bond formation.
3.  **A chain:** Located at the carboxyl-terminal end, which will become the A chain of mature insulin.

### Secretion and Physiological Activity

*   **Co-Secretion:** Upon stimulation of the beta cells (primarily by rising plasma glucose levels), the secretory granules undergo [[exocytosis]]. This releases mature insulin and C-peptide into the portal circulation in an exact 1:1 ratio. 
*   **Escape of Intact Proinsulin:** A small quantity of uncleaved, intact proinsulin typically escapes the processing enzymes and is secreted directly into the bloodstream alongside insulin.
*   **Biological Activity:** Proinsulin has very weak biological efficacy. It possesses only about 10% of the metabolic, blood-glucose-lowering activity of mature insulin. 

### Clinical Significance of the Proinsulin Pathway

*   **Assessment of Beta Cell Function:** Because C-peptide is cleaved from proinsulin and secreted in equimolar amounts with insulin, testing serum C-peptide levels is an excellent clinical tool. It allows physicians to measure a patient's residual endogenous beta cell function, which is especially useful in distinguishing between types of [[diabetes mellitus]] or monitoring patients who are taking exogenous [[Management of Diabetes Mellitus|insulin therapy]] (which does not contain C-peptide).
*   **[[Insulinoma]]:** In the presence of an insulinoma (a functional, insulin-secreting islet cell tumor), the rapid and unregulated production of hormones often leads to the release of abnormally elevated levels of both C-peptide and uncleaved proinsulin into the circulation.

| Precursor Molecule | Size / Molecular Weight | Location of Formation / Processing | Action / Cleavage |
| :--- | :--- | :--- | :--- |
| **Preproinsulin** | 110 amino acids (MW ~11,500) | Ribosomes / Rough endoplasmic reticulum | N-terminal signal peptide is cleaved |
| **Proinsulin** | 86 amino acids (MW ~9,000) | Endoplasmic reticulum / Golgi apparatus | Cleaved by prohormone convertases |
| **Insulin & C-peptide** | Smaller, distinct peptides | Secretory granules | Released via exocytosis |

**Mnemonic to remember the stages of Insulin Synthesis:**
**P**lease **P**repare **I**nsulin **C**arefully
*   **P**reproinsulin
*   **P**roinsulin
*   **I**nsulin
*   **C**-peptide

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
