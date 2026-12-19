---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 731
---

# Strand Directed Mismatch Repair

### Strand Directed Mismatch Repair (MMR)

Strand directed mismatch repair is a highly specialized DNA repair mechanism that corrects errors introduced during [[DNA replication]] that have escaped the proofreading activity of [[DNA polymerase]]. It specifically targets base-base mismatches (e.g., a G paired with a T instead of a C) and small insertions or deletions that distort the double-helical structure of DNA.

The most critical challenge for this system is **strand discrimination**—the ability to distinguish between the correct, parental template strand and the newly synthesized daughter strand containing the error. Choosing the wrong strand would permanently cement the mutation into the genome.

> [!warning] Diagram Alert
> flowchart showing the steps of mismatch repair including recognition cleavage excision resynthesis and ligation

#### Mechanism in Prokaryotes (*E. coli*)

In prokaryotes, strand discrimination relies heavily on DNA methylation. 

1. **Methylation Tagging:** The enzyme Dam methylase normally methylates the N6 position of adenine residues within specific GATC sequences along the DNA backbone. 
2. **Hemimethylated State:** Immediately following DNA replication, the parental strand remains methylated, but the newly synthesized daughter strand is temporarily unmethylated. This creates a transient **hemimethylated state** lasting a few minutes, which serves as the signal for the mismatch repair system to identify the new strand.

**Step-by-Step Enzymatic Process:**
*   **Recognition:** The MutS protein detects the distortion in the DNA double helix caused by the mismatch and binds to it.
*   **Complex Formation:** The MutL protein joins the complex, and together with MutS, they undergo ATP hydrolysis to extrude a loop of DNA, pulling it through the complex until a hemimethylated GATC site is found.
*   **Incision (Nicking):** The MutH protein, functioning as a GATC endonuclease, binds to the hemimethylated sequence. Activated by the MutS-MutL complex, MutH cleaves (nicks) the *unmethylated* (daughter) strand on the 5' side of the G.
*   **Excision:** The unmethylated strand is unwound by DNA helicase II (also known as UvrD helicase) and degraded past the mismatch site by a specific exonuclease. 
    *   If the nick is on the 3' side of the mismatch, Exonuclease I or Exonuclease X is used. 
    *   If the nick is on the 5' side, Exonuclease VII or RecJ nuclease is used.
    *   The exposed single strand is protected by single-strand binding proteins (SSBs).
*   **Resynthesis:** The resulting large gap (hundreds of nucleotides long) is filled by DNA polymerase III, using the intact, methylated parental strand as a template.
*   **Ligation:** Finally, the remaining nick is sealed by DNA ligase.

> **Mnemonic for Prokaryotic Mismatch Repair Proteins:**
> *   **MutS** **S**ees the mismatch (recognizes the error).
> *   **MutL** **L**inks the complex together.
> *   **MutH** **H**acks the DNA (endonuclease that cuts the unmethylated strand).

#### Mechanism in Eukaryotes (Humans)

The eukaryotic mismatch repair system is functionally analogous to the prokaryotic system but involves homologous proteins and a different method of strand discrimination. 

*   **Strand Discrimination:** Unlike in *E. coli*, eukaryotic strand discrimination is **not directed by methylation**. Instead, it relies on recognizing transient single-strand breaks (nicks) from unligated Okazaki fragments on the lagging strand, or through direct interaction with PCNA (Proliferating Cell Nuclear Antigen), the sliding clamp of the DNA polymerase complex. 
*   **Homologous Proteins:** Eukaryotes utilize homologs of MutS and MutL:
    *   **MutS$\alpha$** (a heterodimer of MSH2 and MSH6): Recognizes base-base mismatches and short insertion/deletion loops.
    *   **MutS$\beta$** (a heterodimer of MSH2 and MSH3): Recognizes larger insertion/deletion loops.
    *   **MutL$\alpha$** (a heterodimer of MLH1 and PMS2): Contains the endonuclease activity responsible for the incision step.
*   **Resynthesis:** The gap is filled primarily by DNA polymerase delta (or epsilon), assisted by PCNA, and the nick is sealed by DNA ligase.

#### Comparison of Prokaryotic and Eukaryotic Mismatch Repair

| Feature | Prokaryotes (*E. coli*) | Eukaryotes (Humans) |
| :--- | :--- | :--- |
| **Strand Discrimination** | Based on hemimethylation at GATC sequences | Based on nicks (e.g., Okazaki fragments) and PCNA interaction |
| **Mismatch Recognition** | MutS | MSH2-containing complexes (MutS$\alpha$ and MutS$\beta$) |
| **Endonuclease Activity** | MutH | MLH1/PMS2 complex (MutL$\alpha$) |
| **Resynthesis Enzyme** | DNA polymerase III | DNA polymerase delta / epsilon |

#### Clinical Significance: Lynch Syndrome

Defects in the genes encoding the proteins of the nucleotide mismatch repair system lead to a devastating human disease.

*   **Disease:** Hereditary nonpolyposis colorectal cancer (HNPCC), commonly known as [[Lynch Syndrome|Lynch syndrome]].
*   **Genetics:** It is an autosomal dominant condition. 
*   **Pathophysiology:** Inherited mutations primarily affect the MLH1 and MSH2 genes. A defect in these genes cripples the mismatch repair capability of the cell, leading to a drastically increased mutation rate (genomic instability) and the accumulation of errors.
*   **Clinical Presentation:** Patients have a high lifetime risk (up to 80%) of developing [[colorectal cancer]] at an early age without the extensive polyposis seen in other conditions (like FAP). They are also at significantly increased risk for [[endometrial cancer]], [[ovarian cancer]], and cancers of the stomach and urinary tract.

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
