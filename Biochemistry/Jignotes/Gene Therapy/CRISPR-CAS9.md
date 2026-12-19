---
status: pending
tags: []
subject: Biochemistry
topic: Gene Therapy
up: 785
---

# CRISPR-CAS9

### Overview of CRISPR-Cas9 System

CRISPR-Cas9 stands for **Clustered Regularly Interspaced Short Palindromic Repeats-associated gene 9**. It is a revolutionary genome editing technology adapted from a naturally occurring prokaryotic immune system that confers adaptive immunity to bacteria against invading [[bacteriophages]] (viruses).

In modern Gene Therapy and molecular biology, the CRISPR-Cas9 system has emerged as a highly efficient, site-specific RNA-directed nuclease tool used to manipulate genomic DNA in eukaryotic cells, including human cells.

---

### Components of the CRISPR-Cas9 System

The efficiency of this system relies on a two-component complex:

| Component | Description & Function |
| :--- | :--- |
| **Guide RNA (gRNA)** | A short synthetic RNA composed of a scaffold sequence necessary for Cas-binding and a user-defined ~20 nucleotide spacer that defines the genomic target to be modified. It locates the specific genomic target via base complementarity. |
| **Cas9 nuclease** | A two-domain [[DNA repair Mechanisms\|endonuclease]] protein. Once guided to the specific DNA sequence by the Guide RNA, it acts as "molecular scissors" to cleave both strands of the targeted genomic DNA. |
| **Protospacer adjacent motif (PAM)** | A short DNA sequence (usually 3-4 nucleotides) immediately downstream of the target sequence. The Cas9 nuclease requires the presence of a PAM to bind and cleave the target DNA. |

---

### Mechanism of Action

The mechanism by which CRISPR-Cas9 edits genes occurs in precise, sequential steps:

1.  **Target Recognition:** The Guide RNA binds with the target RNA/DNA and brings the Cas9 nuclease domain to the target DNA.
2.  **Binding:** The complex locates the target sequence that is adjacent to the Protospacer adjacent motif (PAM).
3.  **Cleavage:** The Cas9 nuclease undergoes a conformational change and cleaves both strands of the genomic DNA directly downstream of the PAM sequence.
4.  **Damage Creation:** This cleavage results in a targeted double-strand break (DSB).
5.  **Cellular Repair:** The cell attempts to repair the double-strand break using one of its endogenous repair machineries:
    *   *Non-homologous end joining (NHEJ):* An error-prone mechanism that directly joins the broken ends, often introducing small insertions or deletions (indels). This is primarily used for **Gene knockout** (inactivating a target gene).
    *   *Homologous recombination (HR):* A highly precise repair mechanism that uses a homologous DNA template. In Gene Therapy, a synthetic DNA template is provided to introduce specific, desired sequence changes. This is used for **Gene knock-in** or correcting genetic mutations.

> [!warning] Diagram Alert
> Flowchart demonstrating the CRISPR-Cas9 mechanism from Guide RNA binding to target DNA, Cas9 cleavage creating a double-strand break, and the subsequent repair pathways of NHEJ and Homologous Recombination

---

### Applications in Gene Therapy and Molecular Medicine

The precision and adaptability of CRISPR-Cas9 allow it to sculpt the structure and expression of genomic DNA. Its major clinical and research applications include:

*   **Targeted Mutagenesis:** Generating specific mutations to study disease pathology. This includes creating null/loss-of-function alleles (Gene knockout) or dominant gain-of-function alleles.
*   **Direct Gene Correction:** In situ genomic editing is being actively investigated to cure monogenic disorders. For example, correcting the genetic mutation in [[Sickle Cell Anemia]] and [[Thalassemia]] using CRISPR-Cas9 alongside Zinc finger nucleases.
*   **Modulation of gene expression:** Modified versions of Cas9 (where the nuclease activity is "dead" or deactivated) can be fused to transcriptional activators or repressors to upregulate or downregulate specific genes without altering the DNA sequence.
*   **Restoring Enzyme Activity:** Direct modification of defective enzymes to restore functional activity in cultured human pluripotent stem cells.
*   **Gene deletion and Visualization:** Removing deleterious genes or tagging specific genomic loci with fluorescent proteins for real-time cellular visualization. 

---

### Recent Advances and Variations

*   **C2c2 system (Cas13a):** While traditional CRISPR-Cas9 targets DNA, recently discovered variants like the C2c2 system are RNA-guided RNA-targeting effectors. They specifically cleave RNA, paving the way for altering mRNA/ncRNA levels in human cells without risking permanent genomic DNA changes.
*   **Ex Vivo Gene Therapy:** In current experimental pipelines, CRISPR-Cas9 is primarily used ex vivo. Hematopoietic stem cells or human pluripotent stem cells are extracted from the patient, edited in the lab using CRISPR, and then successfully re-engrafted into the patient to restore normal physiological function.

---

### 🧠 Mnemonic to Remember CRISPR

To remember the core function and steps of CRISPR, use the mnemonic **"CRISP-R"**:

*   **C** - **C**as9 nuclease (the scissors)
*   **R** - **R**NA guided (the GPS)
*   **I** - **I**dentifies PAM sequence
*   **S** - **S**nips the DNA 
*   **P** - **P**roduces double-strand break
*   **R** - **R**epair mechanisms take over (NHEJ or HR)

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
