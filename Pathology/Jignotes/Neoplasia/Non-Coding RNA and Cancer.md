---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 236
---

# Non-Coding RNA and Cancer

**Introduction to Non-Coding RNAs**
The human genome contains vast regions of non-coding DNA that do not translate into proteins but are transcribed into functional RNA molecules. Distinct families of noncoding RNAs (ncRNAs) exist, with the two most clinically important examples being small RNA molecules called microRNAs (miRNAs) and long noncoding RNAs (lncRNAs). These molecules play a fundamental role in regulating normal gene expression, and their dysregulation is increasingly recognized as a major "driver" in the molecular pathogenesis of various cancers.

**MicroRNAs (miRNAs) in Cancer**

*General Characteristics*
*   **Definition:** MicroRNAs (miRNAs) are evolutionarily conserved, endogenous, single-stranded RNA molecules that are characteristically short, consisting of only about 22 nucleotides.
*   **Normal Function:** In healthy cells, miRNAs act as post-translational gene regulators that meticulously control pathways of cell proliferation, [[cell differentiation]], and cell survival.

*The Concept of OncomiRs*
When the expression of miRNAs is altered (either through amplification or deletion), they actively contribute to the initiation and progression of cancer. In this malignant context, they are termed **oncogenic microRNAs** or **oncomiRs**. Depending on their specific target genes, oncomiRs can perform varying functions in tumorigenesis:
*   **Tumour promoter (Oncogenic effect):** Overexpression of certain miRNAs leads to the downregulation and silencing of normal tumour suppressor genes, thereby promoting unregulated tumour growth.
*   **Tumour suppressor effect:** Normal miRNAs often keep growth genes in check. Deletion or loss of function of these specific miRNAs leads to the uncontrolled overexpression of proto-oncogenes.
*   **Pro-apoptotic regulators:** Altered miRNAs can modulate apoptotic pathways, helping cancer cells evade normal programmed cell death (apoptosis).

*Specific Examples of miRNA Dysregulation*
*   **Oncogenic miRNAs:** Overexpression of **miRNA 155** and **miRNA 200** is strongly associated with the development of [[Cutaneous B-Cell Lymphomas|B-cell lymphomas]]. 
*   **Tumour Suppressor miRNAs:** **miRNA 15** and **miRNA 16** normally function as tumour suppressors. Their deletion or loss is a classic molecular feature in the pathogenesis of [[chronic lymphocytic leukemia]] (CLL).

> [!warning] Diagram Alert
> Flowchart illustrating the dual mechanisms of oncomiRs: how overexpression of oncogenic miRNAs suppresses target tumour suppressor genes, and how deletion of tumour suppressor miRNAs leads to the overexpression of oncogenes, both culminating in cancer

**Role of miRNA Processing Enzymes**
The biogenesis of mature functional miRNAs requires specific intracellular processing enzymes. Mutations in these processing mechanisms can globally disrupt cellular miRNA levels, leading to malignant transformation. 
*   **DICER mutation:** Mutations in the DICER enzyme (a crucial ribonuclease that cleaves precursor miRNAs into their mature 22-nucleotide form) are characteristically implicated in cancers of the female genital tract.

**Long Non-Coding RNAs (lncRNAs) in Cancer**
*   Alongside the short miRNAs, long noncoding RNAs (lncRNAs) act as complex cellular address codes and regulatory networks.
*   Alterations in lncRNA networks act as powerful drivers in cancer biology. They frequently interact with the cancer cell epigenome to modify chromatin structure, leading to the silencing or inappropriate activation of large clusters of genes.

**Clinical and Therapeutic Significance**
*   **Diagnostic Biomarkers:** Because specific miRNA and lncRNA profiles are unique to certain tumours, they can serve as highly specific molecular signatures or diagnostic markers for screening, classifying, and monitoring cancers.
*   **Epigenetic Reversibility:** Changes mediated by non-coding RNAs represent epigenetic aberrations rather than structural DNA sequence mutations. This offers a highly promising avenue for targeted therapy; unlike permanent DNA mutations, epigenetic modifications are potentially reversible with targeted pharmacological drugs designed to restore normal gene expression.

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
