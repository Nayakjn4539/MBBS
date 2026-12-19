---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 129
---

# Aspartyl Proteases

### Overview of Aspartyl Proteases

Aspartyl proteases (or aspartic proteases) represent a major class of proteolytic enzymes that utilize an [[aspartic acid]] residue for the catalytic cleavage of a [[Peptide bond formation|peptide bond]]. They are widely distributed across various organisms, ranging from retroviruses to mammals, and play critical roles in biological processes such as digestion, [[blood pressure regulation]], and [[Hepatitis B#Viral Replication|viral replication]].

### Catalytic Mechanism

Unlike [[serine proteases]] or cysteine proteases, aspartyl proteases do *not* form a covalent enzyme-substrate intermediate. Instead, they catalyze the cleavage of peptide bonds via acid-base catalysis driven by proximity and specific alignment.

1. **Active Site Composition:** The [[active site]] typically contains two highly conserved aspartate residues (Asp) positioned close together. 
2. **Water Activation:** One aspartate residue is ionized (acting as a general base) and accepts a proton from a coordinated water molecule. 
3. **Nucleophilic Attack:** This deprotonation activates the water molecule into a potent hydroxyl nucleophile, which attacks the carbonyl carbon of the target peptide bond.
4. **Proton Donation:** Simultaneously, the second, protonated aspartate residue (acting as a general acid) donates a proton to the oxygen of the peptide carbonyl group.
5. **Transition State:** This coordinated attack stabilizes the tetrahedral transition state, leading to the ultimate hydrolysis and cleavage of the polypeptide chain.

> [!warning] Diagram Alert
> Diagram illustrating the acid-base catalytic mechanism of aspartyl proteases, showing the two key aspartate residues and the coordinated water molecule interacting with the target peptide bond

### Key Examples of Aspartyl Proteases

| Enzyme | Source/Location | Primary Function | Clinical/Physiological Significance |
| :--- | :--- | :--- | :--- |
| **[[Pepsin]]** | [[Chief cells]] of the stomach | Protein digestion | Functions at a highly acidic pH (optimum pH ~ 2.0). Secreted as the inactive zymogen pepsinogen to prevent auto-digestion of the gastric mucosa. |
| **Renin** | Juxtaglomerular cells of the [[kidney]] | Cleaves angiotensinogen to angiotensin I | Rate-limiting step in the [[renin-angiotensin-aldosterone system]] (RAAS). Key regulator of [[blood pressure]] and fluid balance. |
| **HIV Protease** | Human Immunodeficiency Virus | Cleaves viral polyproteins into functional units | Essential for the maturation and infectivity of the HIV virion. Forms a homodimer where each monomer donates one Asp to the active site. |
| **Cathepsin D** | [[Lysosomes]] of various cells | Intracellular protein degradation | Involved in cellular turnover, antigen processing, and implicated in tumor metastasis. |

### Clinical Significance and Enzyme Inhibition

Because of their crucial roles in pathology, aspartyl proteases are major pharmacological targets.

*   **Antiretroviral Therapy:** HIV protease inhibitors (e.g., [[ritonavir]], [[saquinavir]], [[indinavir]]) are synthetic molecules modeled as [[transition-state analogs]]. They mimic the tetrahedral intermediate of the viral peptide but cannot be cleaved, thereby binding tightly to the active site and shutting down the production of mature, infectious viral particles.
*   **Antihypertensive Therapy:** Renin inhibitors (e.g., [[aliskiren]]) specifically block the active site of renin, halting the conversion of angiotensinogen and effectively lowering blood pressure.
*   **Pepstatin:** A naturally occurring hexapeptide produced by *Streptomyces* that acts as a highly potent, reversible, classical competitive inhibitor for almost all known aspartyl proteases. It is heavily used in research to study [[Michaelis-Menten theory|enzyme kinetics]].

### Mnemonic

To remember the most clinically important Aspartyl Proteases, remember: 
**H**e **R**eally **P**refers **A**spartate!
*   **H** - HIV protease
*   **R** - Renin
*   **P** - Pepsin
*   **A**spartate - Aspartyl proteases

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
