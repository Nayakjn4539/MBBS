---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 134
---

# Epigenetic Alterations

**Definition and Basic Concept**
Epigenetic Alterations refer to heritable, chemical modifications of [[DNA]] or chromatin that regulate gene expression without altering the primary underlying nucleotide sequence. Unlike frank genetic mutations, these aberrations are potentially reversible, making them a significant focus for modern targeted therapies.

#### Major Mechanisms of Epigenetic Changes
Epigenetic regulation occurs primarily through two major biochemical techniques:
1. **DNA Methylation**: The most common (m/c) mechanism. It typically involves the addition of a methyl group to cytosine residues, which leads to transcriptional silencing of the affected [[Gene|gene]].
2. **Histone Modifications**: Involves processes like histone deacetylation, methylation, or phosphorylation. For example, deacetylation causes chromatin to become highly condensed (heterochromatin), restricting access to [[Cellular Activation#Transcription Factors|transcription factors]] and thereby turning "off" gene expression.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of DNA methylation and Histone deacetylation leading to chromatin condensation and gene silencing

#### Physiological Applications of Epigenetics
In a healthy state, epigenetics plays a crucial role in normal growth, development, and cellular regulation:
*   **[[Genomic Imprinting]]**: Selectively silences either the maternal or paternal allele of certain genes. Defects in this process lead to conditions like [[Prader-Willi syndrome]] or [[Angelman syndrome]].
*   **X-chromosome Inactivation**: Based on Lyon's hypothesis, one of the X chromosomes in females is epigenetically silenced to prevent double-dosing of X-linked genes, resulting in the formation of a [[Chromosomal Sex|Barr body]].
*   **[[Cellular Aging]]**: Progressive epigenetic modifications are linked to the normal physiological process of cellular aging.
*   **Lineage Specificity**: Epigenetics ensures that cells maintain their differentiated state (e.g., an epithelial cell remains epithelial by silencing mesenchymal genes).

#### Role in Pathology and Carcinogenesis
Epigenetic aberrations are a major mechanism in the development of malignancy. 
*   **Silencing of Tumor Suppressors**: Hypermethylation of promoter regions can silence crucial [[tumor suppressor genes]], enabling unregulated cell proliferation.
*   **Lineage-Restricted Cancer Genes**: The state of the "epigenome" determines whether certain genes act as oncogenes or tumor suppressors in a specific tissue.
*   **Hematological Malignancies**: Frequent mutations in epigenetic factors (proteins that regulate DNA methylation and histone modifications) are heavily implicated in [[Myelodysplastic syndrome]] (MDS) and [[Acute myeloid leukemia]] (AML).

#### Differences Between Mutations and Epigenetic Alterations

| Feature | Genetic Mutations | Epigenetic Alterations |
| :--- | :--- | :--- |
| **Basic Defect** | Alteration in primary DNA sequence (e.g., point mutation, deletion) | Chemical modification of DNA or [[histones]] (no sequence change) |
| **Reversibility** | Permanent and irreversible | Potentially reversible |
| **Therapeutic Target** | Generally cannot be directly reversed by drugs | Reversible with specific drugs (e.g., DNA modifying agents) |
| **Examples** | Missense mutations, Frameshift mutations | DNA methylation, Histone deacetylation |

#### Laboratory Detection Methods
Specific diagnostic techniques are required to detect epigenetic modifications, as standard sequencing cannot differentiate methylated from unmethylated DNA.
*   **Sodium Bisulfite Sequencing**: This is the gold standard for detecting DNA methylation. Treatment with sodium bisulfite converts unmethylated cytosine to uracil (which acts like thymine in downstream PCR reactions). Methylated cytosines are protected from this modification and remain unchanged. Sequence comparison then reveals the exact methylation sites.
*   **Immunoprecipitation Assay**: Used to isolate and analyze specific histone modifications or DNA-binding proteins.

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
