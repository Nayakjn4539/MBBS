---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 721
---
# Exons

### Definition and Overview
An **[[Exons\|exon]]** is a segment of a eukaryotic gene consisting of coding DNA that is retained in the mature [[Transcription\|messenger RNA]] (mRNA) after post-transcriptional processing. It contains the essential genetic information that is ultimately translated into the amino acid sequence of a [[Protein|protein]]. 

In eukaryotic genomes, genes are rarely continuous; the coding exons are interspersed with non-coding intervening sequences known as **[[introns]]**. 

> [!warning] Diagram Alert
> Process of pre-mRNA splicing showing the removal of introns and the joining of exons to form mature mRNA

### Post-Transcriptional Processing and Splicing
When a gene is transcribed by RNA polymerase II, the initial product is a large primary transcript known as **heteronuclear RNA** ([[Types of RNA|hnRNA]]) or **pre-mRNA**. This primary transcript contains both exons and introns. To become functional, it must undergo extensive modifications in the [[nucleus]].

*   **Splicing Mechanism:** The process by which introns are excised and exons are linked together to form mature mRNA. 
*   **The Spliceosome:** Splicing is carried out by a large macromolecular complex called the spliceosome. It consists of the primary RNA transcript, more than 60 proteins, and five small nuclear RNAs (**snRNA**).
*   **snRNPs:** The snRNA combines with proteins to form small nuclear ribonucleoprotein particles (**snRNPs** or "snurps" like U1, U2, U4, U5, and U6). These particles recognize specific sequences at the exon-intron junction (splice sites) to precisely cut the RNA, remove the intron as a lariat structure, and ligate the exons together using a 3' to 5' phosphodiester bond. 

> **Mnemonic for Exons vs. Introns**
> **EX**ons are **EX**pressed (they exit the nucleus as mature mRNA).
> **IN**trons go **IN** the trash (they stay in the nucleus and are degraded).

### Comparison of Exons and Introns

| Feature | Exons | Introns |
| :--- | :--- | :--- |
| **Coding Status** | Contains coding sequences for [[amino acids]] | Non-coding intervening sequences |
| **Presence in Mature mRNA** | Present | Absent (spliced out) |
| **Function** | Translated into a protein | Regulatory roles; allowing for alternative splicing |
| **Size and Frequency** | Usually shorter and make up a minor percentage of the genome | Typically much larger, making up the bulk of the primary transcript |

### Alternative Splicing (Differential RNA Processing)
One of the most biologically significant features of exons is their ability to undergo **alternative splicing**. The molecular machinery does not always join exons in a simple, linear 1-2-3-4 sequence. 

*   **Mechanism:** By selectively including or excluding specific exons, using alternative 5'-donor or 3'-acceptor sites, or utilizing different polyadenylation sites, the cell can link exons in different sequences.
*   **Biological Significance:** This allows a single primary transcript to yield multiple distinct mature mRNA molecules, which translate into different protein isoforms. It explains how the roughly 20,000 genes in the human genome can synthesize over 100,000 different proteins. 
*   **Examples:** 
    *   Generation of membrane-bound versus secretory forms of [[IgG#Immunoglobulin G|Immunoglobulin G]] (IgG) in [[B lymphocytes]].
    *   Production of distinct tissue-specific isoforms of the muscle protein [[tropomyosin]].

### Clinical Correlates and Mutations
Since exons carry the actual coding information for protein synthesis, and their correct joining relies on strict recognition of the exon-intron junction, mutations here are highly pathogenic.

*   **[[Thalassemia#Beta-Thalassemia|Beta-thalassemia]]:** Some forms of this severe blood disorder are caused by a point mutation at the exon-intron junction of the beta-globin gene. The spliceosome fails to recognize the correct splice site, leading to the skipping of an exon or the abnormal retention of an intron. This alters the translational reading frame, producing truncated, non-functional beta-globin chains and causing severe anemia.
*   **[[Cystic Fibrosis]]:** The most common mutation (Î”F508) involves the deletion of three consecutive base pairs (an entire codon) within an exon of the CFTR gene. This results in a protein missing a single [[phenylalanine]] residue, which leads to improper protein folding, premature degradation in the [[proteasome]], and failure to reach the cell membrane. 
*   **[[Duchenne Muscular Dystrophy]] (DMD):** Large gene deletions involving one or multiple exons in the massive dystrophin gene shift the reading frame, leading to a complete absence of the [[Muscular Dystrophy|dystrophin]] protein and severe, progressive muscle degeneration.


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
