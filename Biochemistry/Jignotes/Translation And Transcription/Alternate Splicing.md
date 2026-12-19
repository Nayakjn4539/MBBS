---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 742
---

# Alternate Splicing

### Alternate Splicing (Differential RNA Splicing)

Alternate splicing is a highly regulated post-transcriptional modification process occurring in [[Mitochondria\|eukaryotes]] after [[Transcription]] but before [[Translation]]. It involves the selective inclusion or exclusion of specific [[exons]], or the retention of certain [[introns]] during the processing of pre-mRNA (primary transcript). This allows a single [[Gene|gene]] to produce multiple distinct mRNA transcripts, which are then translated into various structurally and functionally different protein isoforms.

#### Biological Significance
*   **Expansion of the [[Proteome]]:** It significantly increases the differential protein-coding potential of the genome. While the human genome contains roughly 20,500 genes, alternative splicing allows for the synthesis of over 100,000 distinct proteins.
*   **Tissue Specificity:** Permits tissue-specific, adaptive, and developmental control mechanisms to dictate which version of a protein is produced based on the cell's immediate needs.
*   **Prevalence:** More than 90% of all human genes undergo alternate splicing.

> [!warning] Diagram Alert
> A flowchart showing a single pre-mRNA transcript with multiple numbered exons being spliced into two different mature mRNAs, each lacking a different exon, leading to two distinct protein isoforms.

#### Mechanisms and Patterns of Alternative Splicing
The spliceosome machinery can process the primary transcript via several distinct mechanisms:

| Splicing Mechanism | Description |
| :--- | :--- |
| **Exon Skipping** | The most common mode. A specific [[Exons\|exon]] is selectively spliced out along with flanking introns. |
| **Intron Retention** | An intron is not removed and remains in the mature mRNA, often leading to a premature stop codon or a novel protein domain. |
| **Alternative 5' Splice Sites** | The spliceosome uses an alternative 5' donor site, altering the 3' boundary of the upstream exon. |
| **Alternative 3' Splice Sites** | The spliceosome uses an alternative 3' acceptor site, altering the 5' boundary of the downstream exon. |
| **Mutually Exclusive Exons** | Only one of two sequential exons is retained in the mature mRNA, never both together. |
| **Alternative Polyadenylation** | Use of different 3' cleavage and poly(A) sites alters the untranslated region (UTR) or the terminal coding sequence of the transcript. |

#### Classic Clinical and Biological Examples

**1. The Calcitonin Gene (Tissue-Specific Splicing)**
A single primary transcript from the calcitonin gene is processed differently depending on the tissue type:
*   *In the [[Thyroid gland]]:* Splicing includes specific exons to produce [[Calcitonin]] (a calcium-regulating hormone).
*   *In the Brain:* The calcitonin-specific exon is skipped, and an alternative exon is retained to produce CGRP (Calcitonin-gene related peptide), which functions as a neuromodulator and vasodilator.

**2. Tropomyosin**
The pre-mRNA of the [[tropomyosin]] gene undergoes extensive alternative splicing to produce at least 8 different tissue-specific mRNA variants (e.g., skeletal muscle, smooth muscle, and non-muscle isoforms), altering the protein's structural properties.

**3. Immunoglobulins (Antibodies)**
During B-lymphocyte maturation, alternative polyadenylation sites generate two distinct forms of [[IgM#Immunoglobulin M|Immunoglobulin M]] ([[IgM]]) or [[IgG]]:
*   **Membrane-bound form:** Retains a hydrophobic transmembrane domain.
*   **Secreted form:** The transmembrane domain is excluded, allowing the antibody to be secreted into the blood.

**4. Glucokinase**
The glucokinase gene has different promoters and undergoes differential splicing to regulate its expression uniquely in the liver compared to the [[pancreas]].

#### Clinical Correlation: Splicing Defects
Mutations that destroy normal splice sites (e.g., mutating the invariant GU at the 5' donor site or AG at the 3' acceptor site) or create cryptic (false) splice sites lead to severe diseases due to the production of aberrant proteins.
*   **[[Thalassemia#Beta-Thalassemia|Beta-thalassemia]]:** Some forms are caused by a point mutation at an exon-intron junction in the beta-globin gene. The spliceosome skips the correct junction, retaining parts of the intron or deleting functional exons, leading to prematurely truncated, non-functional [[hemoglobin]] chains and severe [[Definition and Classification of Anemia|anemia]].

> **Mnemonic for Key Examples of Alternate Splicing:**
> **C**ells **G**enerate **T**remendous **I**soforms
> *   **C** = Calcitonin / CGRP
> *   **G** = Glucokinase
> *   **T** = Tropomyosin
> *   **I** = [[Immunoglobulins]]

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
