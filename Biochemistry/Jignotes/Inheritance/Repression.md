---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 773
---

# Repression

### Principles of Gene Repression

Repression is a fundamental regulatory mechanism in [[Control of gene expression and biochemical activity|Gene expression]] by which the presence of an excess product or a specific molecular signal shuts off the synthesis of a specific protein or enzyme. It prevents the wasteful transcription of genes when their products are not required by the cell. 

Genes in the body are broadly categorized based on their expression patterns:
1. **Constitutive genes (Housekeeping genes):** Expressed at a constant rate in almost all cells as their products are required continuously (e.g., enzymes of [[Glycolysis]]). They are generally not subjected to repression.
2. **Inducible genes:** Expressed only under special circumstances. Their transcription can be increased by an inducer or decreased/halted by a Repressor molecule. For example, the Insulin gene is expressed exclusively in the Beta cells of pancreas and remains in a state of repression in all other cells.

### The Operon Concept and Mechanism of Repression

The [[Operon]] is the coordinated unit of gene expression in prokaryotes. It includes structural genes, control elements, a Regulatory gene, a Promoter, and an Operator site.

#### Components Involved in Repression
*   **Regulatory gene (i gene):** Produces a diffusible protein known as a Repressor protein.
*   **Promoter region:** The specific DNA sequence upstream of the structural genes where [[Inhibitors of RNA Synthesis|RNA polymerase]] (RNAP) attaches to initiate transcription.
*   **Operator site:** A short DNA sequence (e.g., 27 base pairs long in the Lac operon) located directly between the Promoter and the Structural genes. This is the specific binding site for the Repressor molecule.
*   **Co-repressor:** A metabolite (often the end-product of a pathway) that binds to an inactive Apo-repressor to form an active Holo-repressor capable of binding the DNA.

> [!warning] Diagram Alert
> structure of an operon showing the regulatory gene, promoter, operator, and structural genes, illustrating how a repressor protein binds to the operator site to block RNA polymerase

#### Mechanism of Action
1. **Binding:** The active Repressor protein has a strong affinity for the Operator site. 
2. **Physical Hindrance:** When the repressor attaches to the operator, it creates a physical blockade. Even if RNA polymerase identifies and binds to the Promoter, it cannot move forward to transcribe the structural genes. 
3. **Analogy:** This mechanism is functionally similar to a zipper; if a thread is placed across its tracks (the repressor on the operator), the zipper (the RNA polymerase) cannot move further.

### Classical Models of Gene Repression

#### 1. Repression by Heme (Autoregulation)
The biosynthesis of [[Heme]] is tightly controlled through a feedback repression mechanism targeting [[ALA synthase]], the key regulatory enzyme of the pathway.
*   **Signal:** When Heme is produced in plenty, it acts as a Co-repressor.
*   **Complex Formation:** It combines with an inactive Apo-repressor to form an active Holo-repressor.
*   **Transcriptional Arrest:** The Holo-repressor binds to the operator site, shutting off the transcription of the ALA synthase gene. Thus, further production of the enzyme stops, and heme synthesis slows down.

#### 2. The Tryptophan (Trp) Operon (End-Product Repression)
The Tryptophan operon regulates the synthesis of enzymes required to produce the amino acid [[Tryptophan]].
*   When cellular Tryptophan levels are high, the amino acid directly binds to the Tryptophan repressor.
*   This binding activates the repressor, allowing it to attach tightly to the Trp operator gene.
*   Transcription of the tryptophan-synthesizing structural genes is turned off to conserve cellular energy.

#### 3. The Lactose (Lac) Operon (Negative Regulation and Derepression)
The [[Lac operon]] controls the enzymes required for lactose metabolism: Beta-galactosidase (Z gene), Permease (Y gene), and Thiogalactoside transacetylase (A gene). 

*Mnemonic to remember Lac Operon structural genes:* **ZYA** (Zip Your Acetylase)
*   **Z** = Beta-galactosidase
*   **Y** = Permease
*   **A** = Transacetylase

*   **Normal Repressed State:** In the absence of lactose, the regulatory *i gene* continuously produces the Lac repressor (a 150 kD protein). This repressor tightly binds to the 27 bp Operator site, keeping the structural genes repressed.
*   **De-repression (Induction):** When lactose is present, its isomer Allolactose acts as an inducer. It binds to the Lac repressor and alters its conformational structure. The inactivated repressor loses its affinity for the Operator site and detaches, allowing RNA polymerase to freely transcribe the structural genes.

### Comparative Summary of Gene Repression Mechanisms

| System | Signal/Metabolite | Role of Metabolite | State of Repressor | Outcome on Gene Transcription |
| :--- | :--- | :--- | :--- | :--- |
| **Heme Synthesis** | High Heme | Co-repressor | Binds apo-repressor to form active holo-repressor | Repressed (ALA synthase synthesis stops) |
| **Trp Operon** | High Tryptophan | Co-repressor | Activated upon binding tryptophan | Repressed (Tryptophan synthesis halts) |
| **Lac Operon** | Low Lactose | None | Actively bound to the operator | Repressed (Lactose enzymes not made) |
| **Lac Operon** | High Lactose | Inducer | Inactivated, dissociates from operator | De-repressed (Lactose enzymes transcribed) |

### Eukaryotic Gene Repression and Epigenetics

In higher organisms, the regulation of gene expression is significantly more complex and often involves Epigenetic modifications that permanently or transiently repress target genes without altering the underlying DNA sequence.

*   **DNA Methylation:** The addition of methyl groups to cytosine residues, especially at CpG islands in the promoter region, creates a new target for Methylcytosine binding proteins. This causes steric hindrance that prevents transcription factors from binding, leading to profound Gene silencing.
*   **Histone Deacetylation:** Removal of acetyl groups from histones by Histone deacetylases (HDACs) restores a strong positive charge to the histones. This increases their binding affinity to negatively charged DNA, causing the Chromatin to tightly condense into transcriptionally inactive Heterochromatin (repressive chromatin). 
*   **[[Micro-RNA|MicroRNA]] (miRNA) and Small interfering RNA (siRNA):** These non-coding RNA molecules bind to complementary sequences on target mRNA, leading to Translational arrest (if base-pairing has mismatches) or direct mRNA degradation (if base-pairing is perfect). This is widely known as RNA interference.

### Clinical Correlates: Pharmacological De-repression
Certain drugs and hormones can induce enzyme synthesis by circumventing normal repression mechanisms:
*   **[[Barbiturates]]:** Can induce or de-repress the synthesis of ALA synthase, which is why these drugs are contraindicated in patients with certain [[Porphyrias]].
*   **[[Glucocorticoids]]:** Act as inducers to de-repress the expression of Tryptophan pyrrolase and hepatic Transaminases.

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
