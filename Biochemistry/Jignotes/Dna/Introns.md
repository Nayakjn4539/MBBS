---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 720
---
# Introns

Introns are non-coding, intervening nucleotide sequences within a [[Gene|gene]] that are transcribed into the primary transcript (also known as heteronuclear RNA or [[Types of RNA\|hnRNA]]) but are subsequently removed during RNA processing. They separate the coding sequences, which are known as [[exons]]. 

After the removal of introns, the remaining exons are spliced together to form the mature [[Transcription\|messenger RNA]] (mRNA) that will be transported to the cytoplasm for [[translation]] into [[Protein|proteins]]. Introns are a hallmark of eukaryotic genes and are extremely rare in prokaryotes.

> [!warning] Diagram Alert
> process of RNA splicing showing a primary transcript with alternating exons and introns, the formation of a lariat structure, and the final mature mRNA with joined exons

#### Mechanism of Intron Removal (RNA Splicing)
The process of excising introns and joining exons is called RNA splicing, which occurs exclusively in the [[nucleus]].

*   **The Spliceosome Machinery:** The physical removal of most introns is catalyzed by a massive molecular complex known as the spliceosome.
*   **Components:** The spliceosome is composed of the primary transcript, small nuclear RNA (snRNA), and specific proteins. These combine to form small nuclear ribonucleoprotein particles (abbreviated as snRNPs or "snurps"). 
*   **Splice Junction Recognition:** 
    *   The 5' end of an intron (donor site) almost universally begins with the dinucleotide **GU**.
    *   The 3' end of an intron (acceptor site) almost universally ends with the dinucleotide **AG**.
*   **The Cleavage Process:** 
    1. The spliceosome cuts the 5' exon-intron junction.
    2. The cut 5' end of the intron loops back and covalently attaches to a branch point near the 3' end of the intron, forming a structure known as a lariat.
    3. A second cut is made at the 3' intron-exon junction, releasing the lariat, which is subsequently degraded.
    4. The adjacent exons are joined together via a 3' $\rightarrow$ 5' phosphodiester bond.

***Mnemonic to remember splice site boundaries:***
**GU**ys start the sequence, and **AG**e ends it. (Introns start with **GU** and end with **AG**).

#### Self-Splicing Introns
While most introns require the spliceosome for removal, certain specialized introns possess catalytic activity and can splice themselves without the aid of proteins.
*   These are known as [[ribozymes]] (catalytic RNAs).
*   They are categorized into **Group I and Group II introns** and utilize transesterification reactions for self-excision.

#### Biological Roles and Significance of Introns
Although they do not code for the primary polypeptide sequence, introns serve several critical biological functions:
1.  **Alternative Splicing:** By selectively including or excluding certain exons along with introns during processing, a single gene can produce multiple, structurally distinct mature messenger RNA transcripts. This vastly increases the differential protein-coding potential of the genome (e.g., producing tissue-specific protein isoforms).
2.  **Evolutionary Advantage (Exon Shuffling):** Introns separate functional domains of coding information, which permits genetic rearrangement by recombination to occur more rapidly, accelerating the evolution of new biologic functions.
3.  **Host for Non-coding RNAs:** Many small nucleolar RNAs (snoRNAs) and microRNAs (miRNAs) are localized within the intronic regions of certain genes and are released during the splicing process.

#### Introns vs. Exons
| Feature | Introns | Exons |
| :--- | :--- | :--- |
| **Coding status** | Non-coding intervening sequences | Coding sequences |
| **Presence in mature mRNA** | Absent (spliced out) | Present (joined together) |
| **Fate** | Excised as a lariat and degraded | Translated into [[amino acids]] |
| **Prevalence** | Abundant in eukaryotes; absent/rare in prokaryotes | Present in both eukaryotes and prokaryotes |

#### Clinical Significance of Introns and Splicing

*   **[[Beta Thalassemia\|Beta-Thalassemia]] ($\beta$-thalassemia):** Accurate removal of introns is vital. A mutation altering the highly conserved splice junction sequences (e.g., a mutation changing the 5' **GU** to **AU**) prevents the spliceosome from recognizing the donor site. This leads to aberrant splicing, where intronic sequences are retained or exonic sequences are deleted, shifting the translational reading frame. This blocks normal beta-globin chain production, resulting in severe [[Definition and Classification of Anemia|anemia]] and Beta-Thalassemia.
*   **[[Systemic Lupus Erythematosus]] (SLE):** This is an autoimmune disease characterized by the production of autoantibodies against host nuclear proteins. A classic target of these autoantibodies are the snRNPs (snurps) that are responsible for intron removal.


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
