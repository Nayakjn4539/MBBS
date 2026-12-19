---
status: pending
tags: []
subject: Physiology
topic: Principles Of Digestion And Absorption
up: 698
---

# Absorption of Proteins

### Overview of Protein Absorption
Unlike carbohydrates, which can only be absorbed in the form of monomers, proteins can be absorbed across the intestinal epithelium as single [[amino acids]] as well as small oligomers, specifically dipeptides and tripeptides. The vast majority of protein absorption is rapid and occurs predominantly in the [[Parts of GI System|duodenum]] and jejunum. Absorption in the ileum is relatively slow and minimal because most assimilation is completed in the proximal segments of the small intestine. 

### Apical Membrane Transport Mechanisms
The assimilation of protein products across the apical brush border membrane of [[Absorption of Carbohydrates|enterocytes]] utilizes distinct, specialized transport systems for free amino acids versus small peptides. 

| Transport Entity | Main Transporter / Mechanism | Driving Ion / Gradient | Key Features |
| :--- | :--- | :--- | :--- |
| **Free Amino Acids** | Multiple specific transporters (at least 7 distinct systems) | Na+ (in 5 systems) <br> Cl- (in 2 systems) | Primarily utilizes [[secondary active transport]] (similar to the Na+-glucose co-transporter). |
| **Di- & Tripeptides** | Peptide transporter 1 (PepT1) | H+ (Protons) | Functions as a proton-coupled symporter. The necessary proton gradient is maintained by apical sodium/hydrogen exchangers (NHEs). |

### Intracellular Digestion and Basolateral Exit
*   **Cytosolic Hydrolysis:** Once inside the cytosol of the enterocyte, the majority of absorbed dipeptides and tripeptides undergo a final stage of digestion. Intracellular peptidases hydrolyze these short peptides to liberate free amino acids for use within the cell or export to the body.
*   **Basolateral Exit:** The resulting free amino acids exit the cell across the basolateral membrane to enter the portal bloodstream. 
*   *Note:* A very small proportion of dipeptides and tripeptides may bypass cytosolic hydrolysis entirely and be transported directly into the blood in their intact form.

> [!warning] Diagram Alert
> flowchart showing the apical absorption of amino acids via Na+ co-transport and di/tripeptides via the PepT1 proton-coupled symporter, followed by intracellular peptide hydrolysis by cytosolic peptidases and basolateral exit of amino acids into the bloodstream

### Clinical Significance & Pathologies
A key feature of gastrointestinal protein absorption is its robust redundancy. Because the gut can independently absorb both free amino acids and intact short peptides, genetic mutations targeting specific amino acid transporters rarely result in severe systemic nutritional deficiencies. 

*   **[[Cystinuria]]:**
    *   **Defect:** A heterogeneous congenital defect affecting the transport of basic amino acids (specifically [[cysteine]]) in both the intestinal and renal tubular epithelia.
    *   **Presentation:** Patients frequently form kidney stones because unabsorbed, relatively insoluble cysteine accumulates in the urine. 
    *   **Nutritional Status:** Nutritional deficiencies do not occur because cysteine is successfully absorbed across the gut via the intact PepT1 peptide transport pathway.
*   **Hartnup disease:**
    *   **Defect:** A rare inborn error of metabolism caused by mutations in *SLC6A19*, a sodium-independent transporter responsible for neutral amino acids. 
    *   **Presentation:** Leads to the loss of neutral amino acids in the urine. Clinical signs include psychiatric issues, intellectual disability, short stature, unsteady gait, and headaches. 
    *   **Nutritional Status:** Similar to cystinuria, overt nutritional deficiencies are largely avoided because the peptide transport mechanisms compensate for the lack of monomeric amino acid uptake.

> **Mnemonic to remember specific transporter defects:**
> *   **H**artnup disease **H**alts **N**eutral amino acids.
> *   **C**ystinuria **C**an't transport **B**asic amino acids (Remember the basics as **COLA**: **C**ysteine, **O**rnithine, **L**ysine, **A**rginine).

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
