---
status: pending
tags: []
subject: Biochemistry
topic: Translation And Transcription
up: 754
---

# Anti Sense Therapy

### Concept of Antisense Therapy
Antisense Therapy is a form of nucleic acid-based treatment designed to silence or knockdown the expression of specific genes. During normal [[Transcription]], a gene produces a "sense" Messenger RNA (mRNA) that carries the coding sequence for protein [[Translation]]. If a synthetic or natural nucleotide sequence that is complementary to this mRNA is introduced into the cell, it is termed "antisense." 

By binding specifically to the target mRNA, the Antisense Oligonucleotide traps the normal mRNA, creating a double-stranded complex that prevents the cellular machinery from translating the mRNA into a functional protein. This technique is a crucial tool in Reverse Genetics (studying a trait from gene to phenotype) and therapeutic medicine.

> [!warning] Diagram Alert
> Flowchart demonstrating the principle of antisense therapy, showing a sense mRNA strand binding with an exogenously introduced complementary antisense RNA/DNA strand, resulting in blocked translation at the ribosome

### Mechanisms of Action
The binding of antisense molecules to their target Messenger RNA (mRNA) stops protein biosynthesis through two primary mechanisms:

1. **Steric Hindrance (Translation Arrest):** The physical presence of the hybridized double-stranded sense-antisense complex prevents ribosomes from moving along the mRNA, directly blocking Translation.
2. **Targeted Degradation (RNA interference (RNAi)):** The formation of a double-stranded RNA molecule triggers cellular defense and regulatory mechanisms that actively degrade the target mRNA.
   * **Dicer:** An endonuclease enzyme that cleaves double-stranded RNA into short, 21-nucleotide fragments.
   * **RNA-induced silencing complex (RISC):** A multiprotein complex that incorporates the guide (antisense) strand.
   * **Argonaute (Ago/Slicer):** The catalytic component of RISC that cleaves the target mRNA sequence that is complementary to the bound antisense guide strand.

### Types of Antisense Molecules
Antisense molecules can be engineered in multiple formats to improve stability, specificity, and cellular uptake:

| Molecule Type | Characteristics & Features |
| :--- | :--- |
| **Antisense DNA/RNA Oligonucleotides** | Short synthetic sequences (typically 7 to 21 nucleotides in length) that directly hybridize to the target mRNA. |
| **Small-interfering RNA (siRNA)** | Exogenously introduced short double-stranded RNA that is processed by Dicer and utilizes the RISC pathway to trigger highly specific mRNA degradation. |
| **Micro-RNA (miRNA)** | Endogenously encoded short RNAs (derived from pri-miRNA and pre-miRNA) that regulate gene expression. Synthetic mimics can be used therapeutically. |
| **Peptide nucleic acid (PNA)** | Artificial nucleic acid analogs possessing a polypeptide backbone instead of a sugar-phosphate backbone. Highly resistant to enzymatic degradation. |

### Methods of Delivery
Successfully delivering highly charged, easily degradable nucleic acids into the target cells is a major challenge in Antisense Therapy. 
* **Liposome Encapsulation:** Packaging the antisense oligonucleotides inside lipid bilayers that can fuse with the cell membrane, protecting the nucleic acids from nucleases.
* **Recombinant Vectors / Transfection:** A gene (or portion of it) is inserted into a vector downstream of a promoter in the **reverse orientation**. When transfected into the host cell, the cell's own machinery transcribes this reversed gene into Antisense RNA, which hybridizes with the normal cellular "sense" mRNA.
* **Cationic Lipids:** Used as transfection reagents (e.g., i-Fect) to deliver agents like Dicer-substrate siRNAs across cell membranes (e.g., intrathecal injection into the spinal cord).

> [!warning] Diagram Alert
> Diagram illustrating different delivery methods of antisense oligonucleotides, including liposome encapsulation and viral vector-mediated reversed-gene transcription

### Clinical and Therapeutic Applications
Because of its ability to target the root genetic cause of a disease, Antisense Therapy is actively being used and investigated for a wide array of pathological conditions:

* **Infectious Diseases / Virology:** 
  * Inhibition of Human Immunodeficiency Virus (HIV) replication (e.g., using Peptide nucleic acid (PNA) to inhibit the translation of the HIV viral transcript *gag-pol*).
  * Treatment of [[Hepatitis C|Hepatitis C virus]] using sequence-specific Small-interfering RNA (siRNA).
* **Oncology (Cancer Therapy):**
  * Silencing [[Oncogenes]] responsible for unregulated cell growth.
  * Targeting *Has-ras* and *bcl-2* oncogenes using Peptide nucleic acid (PNA).
  * Treating Malignant glioma (brain tumor) by targeting the overproduced Insulin-like growth factor I (IGF-I).
  * Treating Prostate cancer by targeting the Insulin-like growth factor I receptor (IGF-IR).
* **Metabolic Disorders:** Used in the management of severe Hyperlipoproteinemias.
* **Neurology and Pain Management:** Knockdown of the NTS2 gene (a G-protein-coupled receptor) using Dicer-substrate siRNAs to reduce intractable chronic pain. 
* **Neurodegenerative Diseases:** Preclinical trials utilizing RNA interference (RNAi) to silence disease-causing genes in incurable neurological disorders (e.g., targeting mutant huntingtin proteins in [[Huntington's Disease|Huntington disease]]).

> **Mnemonic: "TRAP" the mRNA!**
> **T**ranslation arrest (blocks ribosomes)
> **R**NA interference (RISC/Dicer degradation)
> **A**ntisense sequence (complementary base pairing)
> **P**eptide nucleic acids (PNA - stable artificial analogs)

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
