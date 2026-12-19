---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 752
---
# Micro RNA

### MicroRNA (miRNA)

[[Micro-RNA|MicroRNA]] (miRNA) are small, endogenous, single-stranded, non-coding RNA molecules (typically 21–25 nucleotides in length) that play a critical role in the post-transcriptional regulation of gene expression. By targeting specific [[Transcription\|messenger RNA]] (mRNA) transcripts, they dictate cellular functions such as proliferation, differentiation, apoptosis, and developmental timing.

> [!warning] Diagram Alert
> Flowchart of MicroRNA biogenesis and mechanism of action

#### Biogenesis of MicroRNA
The formation of functional miRNA is a multi-step process spanning both the nucleus and the cytoplasm. 

1. **Transcription:** The miRNA-encoding genes are transcribed in the nucleus by [[Inhibitors of RNA Synthesis|RNA Polymerase II]] into a large primary transcript known as **Pri-miRNA**. Like standard mRNA, it possesses a 5' cap and a 3' Poly-A tail and has an extensive hairpin-like secondary structure.
2. **Nuclear Processing:** A nuclease complex composed of **Drosha-DGCR8** trims the 5' cap and 3' Poly-A tail of the Pri-miRNA, reducing it to a short hairpin RNA (~70 nucleotides) called **Pre-miRNA**.
3. **Nuclear Export:** The Pre-miRNA is transported out of the nucleus and into the cytoplasm through nuclear pores by the transport protein **Exportin-5**.
4. **Cytoplasmic Processing:** In the cytoplasm, an RNase III endonuclease called **Dicer** cleaves the terminal loop of the hairpin, generating a 21–22 nucleotide double-stranded miRNA duplex.
5. **RISC Loading:** The double-stranded RNA is unwound, and one strand (the *guide strand*) is selected and loaded into the **RNA-induced silencing complex** (RISC). The core functional components of RISC are the **Argonaute proteins** (Ago 1-4).

> **Mnemonic:** To remember the sequence of enzymes and transporters in miRNA biogenesis, use **"Dr. Ex Dices Risks"** 
> **Dr**osha (Nucleus) $\rightarrow$ **Ex**portin-5 (Transport) $\rightarrow$ **Dicer** (Cytoplasm) $\rightarrow$ **RISC** (Activation)

#### Mechanism of Action: RNA Interference (RNAi)
The mature miRNA-RISC complex regulates gene expression by binding to matching "seed sequences" typically located in the **3' untranslated region** (3' UTR) of the target messenger RNA. The functional outcome depends on the degree of base-pairing complementarity:

| Degree of Complementarity | Molecular Consequence | Functional Outcome |
| :--- | :--- | :--- |
| **Imperfect Match** | Prevents ribosomal machinery from translating the mRNA. | **Translation arrest** (Repression) |
| **Perfect Match** | Induces direct cleavage of the mRNA strand via Argonaute proteins. | **mRNA degradation** |

*Note:* Much of this mRNA decay and translational repression occurs in specialized cytoplasmic processing centers known as **P bodies** (Processing bodies), which contain high concentrations of decapping enzymes and exonucleases. This overarching process of gene silencing via small RNAs is known as **RNA interference** (RNAi).

#### Clinical and Biomedical Significance

Understanding MicroRNA has opened new avenues in molecular diagnostics and therapeutics, especially concerning oncogenesis and genetic disorders.

*   **Cancer & Oncogenesis:** 
    *   **OncomiRs**: Certain miRNAs promote cancer progression by downregulating [[tumor suppressor genes]] (e.g., miR-155 is overexpressed in many B-cell lymphomas).
    *   **Tumor Suppressive miRs**: Deletions or defects in these miRNAs lead to unchecked cellular proliferation. For example, deletions of miR-15 and miR-16 are among the most frequent genetic lesions in [[chronic lymphocytic leukemia]] (CLL).
*   **Enzyme Defects:** Rare ovarian and testicular tumors are associated with germline mutations in the gene encoding the Dicer endonuclease.
*   **Therapeutic Applications:** 
    *   **Gene knockdown technology**: Synthetic small interacting RNAs can be introduced into cells to selectively silence pathogenic genes or oncogenes, serving as a powerful tool in both experimental research and targeted therapy. 
    *   **Antiviral Therapy**: Utilizing RNAi to target viral RNA sequences (e.g., targeting [[Hepatitis C|Hepatitis C virus]] or [[Human Immunodeficiency Virus]]) is a rapidly expanding field of pharmacotherapeutics. 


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
