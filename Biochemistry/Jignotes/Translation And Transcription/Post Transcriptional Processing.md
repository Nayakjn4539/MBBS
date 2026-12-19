---
status: pending
tags: []
  [
    Post_Transcriptional_Processing,
    mRNA_Processing,
    Alternative_Splicing,
    RNA_Editing,
    Spliceosome,
    Beta_Thalassemia,
  ]
subject: Biochemistry
topic: Translation And Transcription
up: 740
---

# Post Transcriptional Processing

### Post-Transcriptional Processing of RNA

The immediate product of [[transcription]] is a precursor molecule known as the `primary transcript or `heteronuclear RNA ([[Types of RNA|hnRNA]]). In eukaryotes, this precursor must undergo extensive enzymatic modifications to become functional, mature messenger RNA (`mRNA), `transfer RNA ([[tRNA]]), or [[Transcription\|ribosomal RNA]] (`rRNA). These modifications take place primarily within the [[nucleus]].

#### Processing of Messenger RNA (mRNA)

Eukaryotic `pre-mRNA undergoes three major modifications before it can be transported to the [[cytoplasm]] for [[translation]].

**1. 5' Capping**

- **Process:** Addition of a 7-methylguanosine cap to the 5' end of the transcript via an unusual 5'-5' `triphosphate linkage.
- **Enzymes Involved:**
  - `Guanylyl transferase (adds GMP).
  - `Guanine-7-methyltransferase (methylates the guanine).
- **Cofactor:** [[S-adenosylmethionine]] (`SAM) acts as the methyl donor.
- **Functions:**
  - Stabilizes the `mRNA` by protecting it from 5' to 3' `exonucleases.
  - Facilitates translation initiation by acting as a recognition signal for the `40S ribosomal subunit and [[translation initiation factors]] (e.g., forming the `43S preinitiation complex).

**2. 3' Poly-A Tailing**

- **Process:** Addition of 40-200 `adenosine residues to the 3' end of the transcript.
- **Signal:** Polyadenylation signal (AAUAAA) triggers cleavage of the `primary transcript` just downstream of this sequence.
- **Enzyme:** Polyadenylate polymerase (template-independent, requires [[Adenosine Triphosphate|ATP]]).
- **Functions:**
  - Protects the 3' end from `exonucleolytic degradation.
  - Facilitates the exit of mature `mRNA` from the `nucleus` to the `cytoplasm`.

**3. RNA Splicing (Removal of Introns)**

- **Process:** Excision of non-coding [[introns]] and the ligation of functional coding sequences called [[exons]].
- **Machinery:** Carried out by a large ribonucleoprotein complex called the `spliceosome.
- **Components:** Spliceosomes are composed of the `primary transcript`, `small nuclear RNAs ([[snRNAs]] like U1, U2, U4, U5, and U6), and associated proteins. Together, they form `small nuclear ribonucleoproteins (`snRNPs or "snurps").
- **Mechanism:**
  1.  The `spliceosome` recognizes specific `splice sites at the exon-intron junctions.
  2.  Cleavage occurs at the 5' splice site, and the intron loops back on itself to form a `lariat structure.
  3.  A second cleavage occurs at the 3' splice site, releasing the `lariat.
  4.  The two adjacent `exons` are joined via a 3' to 5' `phosphodiester bond.

> [!warning] Diagram Alert
> flowchart showing conversion of primary transcript to mature mRNA with 5 prime capping poly A tailing and splicing via lariat formation

> **Mnemonic for mRNA Processing Steps:**
> **C**ell **P**rotects **S**equence
> **C**apping (5')
> **P**olyadenylation (3')
> **S**plicing

#### Alternative Splicing (Differential RNA Processing)

This process allows a single [[Gene|gene]] to produce multiple different [[Protein\|proteins]] (isoforms) by joining `exons` in varying combinations or utilizing alternative `polyadenylation sites.

- **Clinical/Physiological Examples:**
  - **[[Immunoglobulins]]:** Alternative polyadenylation produces either membrane-bound or secretory `IgG antibodies from the same transcript in [[B lymphocytes]].
  - **Calcitonin gene:** Spliced to produce [[calcitonin]] in the [[thyroid gland]] and `calcitonin gene-related peptide (`CGRP) in the `brain.
  - **[[Tropomyosin]]:** Generates different tissue-specific isoforms in various `muscle tissues.

#### RNA Editing

An exception to the `central dogma of molecular biology, where coding information is altered at the `mRNA` level _after_ transcription.

- **Classic Example - [[Apolipoproteins|Apolipoprotein B]] (`ApoB) Gene:**
  - **In the Liver:** The transcript remains unchanged and is translated into full-length ApoB100.
  - **In the Intestine:** The enzyme `cytidine deaminase alters a single base (converting a CAA codon to a UAA `stop codon). This early termination results in a truncated protein called `ApoB48.
- **Another Example:** `Glutamate receptors in the `brain`(adenosine to inosine conversion changes glutamine to arginine, altering`ion channel properties).

#### Processing of tRNA and rRNA

While `mRNA` processing is the most highly tested, `tRNA` and `rRNA` also undergo significant maturation.

| RNA Type | Post-Transcriptional Modifications                                                                                                                                                                                                                                                                                                                                                                   |
| :------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **tRNA** | â€¢ **Trimming:** Removal of extra nucleotides from the 5' and 3' ends (catalyzed by `Ribonuclease P, a functional `ribozyme).<br>â€¢ **CCA Addition:** Addition of the CCA sequence at the 3' end by `nucleotidyltransferase (serves as the [[amino acid attachment site]]).<br>â€¢ **Base Modification:** Formation of unusual bases like `pseudouridine, `ribothymidine, and `dihydrouridine. |
| **rRNA** | â€¢ **Cleavage:** A single large precursor (45S rRNA in eukaryotes) is cleaved into smaller mature components (`18S rRNA, [[28S rRNA]], and `5.8S rRNA).<br>â€¢ **Methylation:** Extensive base methylation occurs in the `nucleolus.                                                                                                                                                            |

#### Clinical Correlations of RNA Processing

| Clinical Condition                          | Biochemical Defect / Pathogenesis                                                                                                                                                                                                                                                                             |
| :------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **[[Beta Thalassemia\|Beta-Thalassemia]]**  | A mutation often occurs at the exon-intron splice junction of the `beta-globin gene. This prevents proper removal of `introns`, leading to a frameshift or premature degradation of the `mRNA`. The result is a deficiency or complete absence of `beta-globin chains (causing severe `hemolytic anemia). |
| **[[Systemic Lupus Erythematosus]]** (`SLE) | An `autoimmune disease where the body produces `autoantibodies against its own cellular components. Highly specific anti-Smith antibodies target the `snRNPs` (`spliceosome`proteins), directly interfering with normal`mRNA splicing.                                                                    |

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
