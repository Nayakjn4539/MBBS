---
status: pending
tags: []
subject: Biochemistry
topic: Dna
up: 724
---

# Repeat Sequences of DNA

### Genomic Distribution of DNA
The human genome is highly complex, and only a very small fraction of it actually codes for proteins. 
*   **Unique Sequences:** Approximately 50% of human DNA consists of unique or non-repetitive sequences. However, only 1-2% of the total human DNA contains protein-coding genes.
*   **Noncoding Sequences:** About 90% of the DNA consists of noncoding intervening sequences, known as [[introns]].
*   **Repetitive Sequences:** Between 30% and 50% of the human genome is composed of repetitive sequences. These can be clustered at specific regions or interspersed randomly throughout the genome.

> [!warning] Diagram Alert
> classification of DNA repeat sequences showing highly repetitive satellite DNA, moderately repetitive interspersed elements, and tandem repeats

### Classification of Repeat Sequences

Repetitive DNA is broadly categorized based on the number of repetitions, length of the repeating unit, and genomic distribution.

#### 1. Highly Repetitive Sequences (Satellite DNA)
*   **Structure:** Consist of short sequences, typically 5 to 500 base pairs in length.
*   **Repetition:** Repeated 1 to 10 million times in tandem per haploid genome.
*   **Location:** Mostly clustered at the centromeres and [[Telomere|telomeres]] of the [[chromosomes]].
*   **Function:** They are transcriptionally inactive and primarily play a structural role in maintaining chromosome integrity and segregation. Also referred to as simple-sequence repeats.

#### 2. Moderately Repetitive Sequences
These sequences are present in a few to less than a million copies per haploid genome. They encompass sequences that code for highly abundant products, such as ribosomal RNAs (rRNAs) and histone genes. They are subclassified into two major mobile elements:

*   **Long Interspersed Repeat Sequences (LINEs):** 
    *   Length: 6–7 kilobase pairs (kbp).
    *   Copy Number: Repeated about 20,000 to 50,000 times in the genome. Example: L1 elements.
*   **Short Interspersed Repeat Sequences (SINEs):** 
    *   Length: 70–300 base pairs (bp).
    *   Copy Number: Repeated around 100,000 to 500,000 times.
    *   The **Alu family** is a classic example of SINEs, accounting for approximately 5% of total human DNA.

*Note on Transposition:* Both LINEs and SINEs act as retroposons or transposable elements. They possess the ability to "jump" or move from one genomic location to another via an RNA intermediate, utilizing the enzyme [[reverse transcriptase]].

#### 3. Inverted Repeats
*   These are regions of DNA where a sequence reads identically forward and backward on complementary strands. 
*   While short inverted repeats occur frequently by chance, longer ones have the potential to form stable cruciform structures or hairpin loops. 
*   There are approximately 2 million inverted repeats in the human genome, averaging about 200 bp in length.

### Tandem Repeats and DNA Polymorphisms
Sequences consisting of short, adjacent repetitions are highly variable among individuals, providing the basis for DNA polymorphism.

*   **Minisatellites (Variable Number Tandem Repeats or VNTRs):** Have repeat sizes of 15–70 base pairs. The total extended length is usually 1 to 3 kilobases.
*   **Microsatellites (Short Tandem Repeats or STRs):** Have smaller repeat sizes of 2–6 base pairs. 
    *   A common example is alternating AC repeats on one strand and TG on the other. 
    *   These occur at 50,000 to 100,000 locations in the genome. 
    *   Because the exact number of repeats varies greatly between individuals (heterozygosity), they are extremely useful for creating genetic linkage maps.

### Clinical Significance: Trinucleotide Repeat Disorders
An abnormal expansion of microsatellite repeat sequences (specifically trinucleotides) leads to a phenomenon known as dynamic mutation. This expansion alters gene expression or protein function and is implicated in several severe neurodegenerative diseases and neuromuscular diseases.

| Disease | Defective Trinucleotide Repeat |
| :--- | :--- |
| **[[Genetic Disorders\|Fragile X syndrome]]** | **CGG** repeat |
| **[[Huntington's Disease\|Huntington's chorea]]** | **CAG** repeat |
| **[[Myotonic dystrophy]]** | **CTG** repeat |
| **Spinobulbar muscular atrophy** ([[Kennedy disease]]) | **CAG** repeat |

> **Mnemonic for Trinucleotide Repeat Disorders:**
> *   **C**an't **A**im **G**reat = **CAG** for **Huntington's chorea** (movement disorder)
> *   **C**hromosome **G**oes **G**iant = **CGG** for **Fragile X syndrome**
> *   **C**an't **T**erminate **G**rip = **CTG** for **Myotonic dystrophy** (characterized by delayed muscle relaxation/myotonia)

### Applications of Repeat Sequences in Medicine
*   **DNA Fingerprinting (DNA Profiling):** Uses VNTRs and microsatellites because their lengths are uniquely specific to each individual (except monozygotic twins).
*   **Forensic Medicine:** Crucial for establishing identity from minute biological samples (blood, semen, hair).
*   **Paternity Testing:** Comparing microsatellite length polymorphisms between a child and potential parents.
*   **[[Genetic Counseling and Screening|Genetic Counseling]] and [[Linkage Analysis]]:** Tracing the inheritance of disease-causing alleles in affected families using adjacent microsatellite markers.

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
