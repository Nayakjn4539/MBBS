---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 777
---
# Regulation of Gene Expression

### Overview of Gene Expression
[[Control of gene expression and biochemical activity|Gene expression]] is the multistep process by which the genetic information encoded in DNA is transcribed into mRNA and translated into a functional protein. Regulation of this process dictates cellular differentiation, adaptation, and morphological changes. 

Genes are broadly classified into two categories based on their expression patterns:
*   **Constitutive Genes (Housekeeping Genes):** Genes that are expressed at a relatively constant rate in almost all cells, as their products are continuously required for basal cellular functions (e.g., enzymes of glycolysis).
*   **Inducible/Regulated Genes:** Genes whose expression is turned on (induced) or off (repressed) in response to specific molecular signals, nutritional status, or environmental changes.

---

### Regulation of Gene Expression in Prokaryotes

In prokaryotes, genes are continuously regulated primarily at the level of transcription through a coordinated unit called an [[operon]].

#### The Operon Concept
An operon is a linear array of structural genes involved in a related metabolic pathway, governed by common regulatory elements. 

**1. [[Lac Operon]] (Lactose Operon)**
The Lac operon in *Escherichia coli* is an inducible operon responsible for lactose metabolism. It is controlled by both negative and positive regulation.
*   **Structural Genes:** 
    *   **Lac Z:** Codes for $\beta$-galactosidase (hydrolyzes lactose into glucose and galactose).
    *   **Lac Y:** Codes for permease (transports lactose into the cell).
    *   **Lac A:** Codes for thiogalactoside transacetylase.
*   **Regulatory Elements:**
    *   **i Gene:** Produces the repressor protein.
    *   **Promoter (p):** The binding site for [[Inhibitors of RNA Synthesis|RNA polymerase]].
    *   **Operator (o):** The binding site for the repressor protein.

> [!warning] Diagram Alert
> Flowchart demonstrating the structure of the Lac Operon including the regulatory gene, promoter, operator, and structural genes Z, Y, and A

**Mechanism of Lac Operon Regulation:**
*   **Negative Control (Absence of Lactose):** The repressor protein binds tightly to the operator site. This creates steric hindrance, blocking RNA polymerase from transcribing the structural genes (operon is "switched off").
*   **Negative Control (Presence of Lactose):** Lactose (or its isomer allolactose) acts as an inducer. It binds to the repressor protein, causing a conformational change that prevents the repressor from binding the operator. RNA polymerase can now transcribe the genes (derepression).
*   **Positive Control (Catabolite Repression):** Preferred usage of glucose over lactose. If glucose is present, intracellular cAMP levels drop. In the absence of glucose, cAMP levels rise and bind to the Catabolite Activator Protein (CAP). The cAMP-CAP complex binds upstream of the promoter, greatly enhancing the recruitment of RNA polymerase (operon is fully "switched on").

**2. Tryptophan Operon (Trp Operon)**
A repressible operon where the end-product, tryptophan, acts as a **corepressor**. High levels of tryptophan activate the repressor to halt transcription. It is also regulated by attenuation, a process where transcription begins but is prematurely halted depending on tryptophan availability.

---

### Regulation of Gene Expression in Eukaryotes

Eukaryotic gene regulation is highly complex and occurs at multiple levels ranging from chromatin structure to post-translational modifications. 

#### 1. Regulation at the DNA and Chromatin Level

**A. Epigenetics**
Epigenetics refers to reversible, heritable chemical modifications of DNA and histones that impact chromatin structure and gene expression without altering the actual nucleotide sequence.

*   **DNA Methylation:** Usually occurs at cytosine residues within CpG islands located in promoter regions. Mediated by DNA methyltransferases. Hypermethylation leads to gene silencing (repressive chromatin), whereas demethylation activates transcription.
    *   *Mnemonic:* **M**ethylation makes DNA **M**ute. 
*   **Histone Modification:** Also known as the "Histone code".
    *   **Histone Acetylation:** Catalyzed by Histone acetyltransferases (HATs). Neutralizes the positive charge of histones, reducing their affinity for negatively charged DNA. This unwinds the chromatin into euchromatin (permissive chromatin), allowing transcription factors to access promoters.
    *   *Mnemonic:* **A**cetylation makes DNA **A**ctive.
    *   **Histone Deacetylation:** Catalyzed by Histone deacetylases (HDACs). Leads to chromatin condensation and silencing.

| Modification | Target | State of Chromatin | Impact on Transcription |
| :--- | :--- | :--- | :--- |
| **Methylation** | Cytosine in CpG islands | Condensed / Repressive | Gene Silencing (Inactivated) |
| **Acetylation** | Lysine residues of Histones | Open / Permissive | Gene Activation |

**B. Gene Amplification**
A process where the number of specific genes available for transcription is increased. 
*   *Clinical Correlation:* Malignant cells can develop resistance to the anticancer drug methotrexate by amplifying the gene for dihydrofolate reductase.

**C. Gene Rearrangement**
Different gene segments are brought together in unique combinations to generate diversity.
*   *Clinical Correlation:* During B-lymphocyte development, Variable (V), Diversity (D), and Joining (J) segments undergo somatic recombination to produce an enormous repertoire of diverse [[immunoglobulins]] (antibodies).

**D. Transposons (Jumping Genes)**
Mobile DNA sequences that can migrate to new positions within the genome. Their insertion can activate, inactivate, or alter the expression of surrounding genes.

---

#### 2. Regulation at the Transcriptional Level

The binding of RNA polymerase II to the promoter requires general transcription factors. Specific regulation depends on cis-acting elements and trans-acting factors.

*   **Enhancers and Silencers:** *Cis*-acting DNA sequences that significantly increase (enhancers) or decrease (silencers) the rate of transcription. 
    *   *Key properties:* They can be located upstream or downstream, function over long distances from the promoter, and are orientation-independent.
*   **[[Cellular Activation#Transcription Factors|Transcription Factors]]:** *Trans*-acting proteins that bind to specific DNA sequences (response elements/enhancers) to recruit or block RNA polymerase. They contain specific DNA-binding motifs:

| DNA-Binding Motif | Characteristics / Examples |
| :--- | :--- |
| **Zinc Finger Motif** | Contains a zinc ion. Found in intracellular steroid hormone receptors (e.g., glucocorticoid receptors). |
| **Leucine Zipper Motif** | Formed by amphipathic alpha-helices with leucine residues. Function as dimers. |
| **Helix-Turn-Helix Motif** | First helix stabilizes, second is the recognition helix that binds the major groove of DNA. Found in many developmental regulators. |

**Hormonal Regulation of Transcription:**
1.  **Intracellular Receptors (Steroid Hormones):** Steroid hormones diffuse into the cell, bind to their receptor, and expose a zinc finger motif. The hormone-receptor complex translocates to the nucleus and binds to specific Hormone Response Elements (HREs) (e.g., Glucocorticoid Response Element) to activate or repress target genes.
2.  **Cell-Surface Receptors (Peptide Hormones):** Hormones like glucagon bind membrane receptors $\rightarrow$ activate adenylate cyclase $\rightarrow$ increase cAMP $\rightarrow$ activate PKA $\rightarrow$ phosphorylate cAMP Response Element Binding protein (CREB). Phosphorylated CREB binds to the cAMP Response Element (CRE) to modulate transcription.

> [!warning] Diagram Alert
> Schematic showing the mechanism of steroid hormone action: diffusion across the membrane, binding to the cytosolic/nuclear receptor, dimerization, and binding to the Hormone Response Element (HRE) on DNA

---

#### 3. Regulation at the Post-Transcriptional Level

**A. Alternative Splicing (Differential RNA Processing)**
A single primary pre-mRNA can be spliced in multiple alternative ways (selective inclusion/exclusion of exons, alternative polyadenylation sites) to produce different mature mRNAs, and thus different tissue-specific protein isoforms from a single gene.
*   *Example:* Calcitonin generated in the thyroid gland vs. Calcitonin Gene-Related Peptide (CGRP) in the brain. Membrane-bound vs. secreted immunoglobulins (IgM).

**B. [[Post Transcriptional Processing#RNA Editing|RNA Editing]]**
Coding information in the mRNA is chemically modified post-transcriptionally, altering the translation product. Exception to the central dogma.
*   *Example:* The [[Apolipoproteins|Apolipoprotein B]] gene produces ApoB-100 in the liver. In the intestine, a cytidine deaminase converts a CAA codon in the mRNA to a UAA (stop codon), resulting in the truncated ApoB-48 protein necessary for chylomicron synthesis.

**C. Regulation of mRNA Stability**
The half-life of mRNA in the cytosol dictates how much protein can be translated. AU-rich elements and stem-loop structures in the 3' Untranslated Region (3'-UTR) heavily influence stability.
*   *Iron Metabolism Example:* The mRNA for the transferrin receptor (TfR) has Iron-Responsive Elements (IREs) in its 3'-UTR. When intracellular iron is low, Iron Regulatory Proteins (IRPs) bind to the IREs, stabilizing the mRNA and increasing TfR synthesis. When iron is high, IRPs do not bind, and the mRNA is rapidly degraded. (Conversely, for [[Iron Storage|ferritin]] mRNA, the IRE is at the 5'-UTR; IRP binding blocks translation when iron is low).

---

#### 4. Regulation at the Translational Level

**A. Non-coding RNA (ncRNA) and RNA Interference (RNAi)**
[[Micro-RNA|microRNA]] (miRNA) and small interfering RNA (siRNA) are short (~21-22 nucleotides) non-coding RNAs that mediate gene silencing.
*   They associate with the RNA-induced silencing complex (RISC).
*   The guide strand of the miRNA/siRNA pairs with complementary sequences in the 3'-UTR of target mRNAs.
*   **Translational Arrest:** Occurs if base pairing is imperfect (common with miRNA).
*   **mRNA Degradation:** Occurs if base pairing is perfect (common with siRNA), leading to mRNA cleavage.

---

#### 5. Regulation at the Post-Translational Level

Synthesized proteins undergo diverse modifications to become active or to be targeted for destruction.
*   **Protein Folding:** Mediated by chaperones (e.g., Heat shock proteins).
*   **Proteolytic Cleavage:** Inactive zymogens (e.g., pepsinogen, proinsulin) are cleaved to become fully active.
*   **Covalent Modifications:** Phosphorylation, glycosylation, hydroxylation, etc.
*   **Protein Degradation ([[Ubiquitin-Proteasome Pathway]]):** Defective or unneeded proteins are covalently tagged with [[ubiquitin]] molecules. These tagged proteins are recognized and degraded by the 26S [[proteasome]] complex, an ATP-dependent process essential for cell cycle regulation and disposal of misfolded proteins.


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
