---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 115
---

# Structural Abnormalities of Chromosomes

Structural chromosomal abnormalities occur when there is a physical alteration in the architecture of a chromosome rather than a change in the total number of chromosomes. These abnormalities typically result from chromosome breakage followed by the loss or rearrangement of the genetic material. To be visible by routine banding techniques, a fairly large amount of [[DNA]] (approximately 2 to 4 million base pairs) containing many genes must be involved.

> [!warning] Diagram Alert
> diagram illustrating the various types of structural chromosomal abnormalities including deletion, translocation, inversion, isochromosome, and ring chromosome

### Types of Structural Chromosomal Abnormalities

**1. Deletion**
*   Involves the loss of a portion of a chromosome resulting in the loss of genetic material.
*   It can be a terminal deletion (loss at the end of a chromosome) or an interstitial deletion (loss within the chromosomal arm). 
*   **Clinical Examples:**
    *   **Cri du chat syndrome**: Caused by the deletion of the short arm of chromosome 5 (5p). Characterized by a distinctive cat-like cry, [[Congenital Toxoplasmosis|microcephaly]], and mental retardation.
    *   **[[DiGeorge syndrome]]**: Caused by a microdeletion on the long arm of chromosome 22 (del 22q11.2). Presents with thymic hypoplasia, parathyroid hypoplasia (leading to [[hypocalcemia]]), cleft lip/palate, and congenital heart defects.

**2. Translocation**
*   Defined as the exchange of chromosomal segments between non-homologous chromosomes.
*   **Reciprocal Translocation**: Symmetrical exchange of segments between two chromosomes with no net loss of genetic material.
    *   *Example:* Philadelphia chromosome t(9;22) commonly seen in [[Chronic Myeloid Leukemia]] (CML). 
*   **Robertsonian Translocation**: Fusion of two acrocentric chromosomes at their centromeres, resulting in one large chromosome and the loss of the very short arms.
    *   *Example:* t(14;21) which is responsible for about 4% of cases of [[Down syndrome]].

**3. Inversion**
*   Occurs when a single chromosome undergoes two breaks, and the intervening segment is inverted (turned 180 degrees) before the breaks rejoin.
*   Usually does not cause clinical abnormalities in the carrier as there is no net loss or gain of DNA, but can lead to unbalanced gametes during [[meiosis]].

**4. Isochromosome**
*   A structural abnormality where one arm of a chromosome is lost and the remaining arm is duplicated.
*   This results in a chromosome consisting of two identical short arms or two identical long arms, leading to partial monosomy and partial trisomy.
*   *Example:* An isochromosome of the long arm of the X chromosome can be seen in some cases of [[Turner syndrome]].

**5. Ring Chromosome**
*   Formed when both ends (telomeres) of a chromosome are lost, and the two damaged ends fuse together to form a circular structure.
*   Results in the loss of genetic material from both ends of the chromosome.

**6. Insertion**
*   The addition of a piece of chromosomal material from one chromosome into a non-homologous chromosome.

### Nomenclature of Chromosomal Segments
To understand the structural notations, standard cytogenetic terminology is used:
*   The short arm of a chromosome is designated as **p** (for *petit*).
*   The long arm of a chromosome is designated as **q**.
*   Each arm is divided into regions, bands, and sub-bands (e.g., Xp21.2).

### Diagnostic Techniques for Structural Abnormalities
Detecting these specific changes is crucial for diagnosing various genetic disorders and neoplasms.
*   **Karyotyping**: Used for detecting larger structural abnormalities like major deletions and translocations.
*   **[[Fluorescence In Situ Hybridization]] (FISH)**: Uses fluorescent probes to detect very subtle microdeletions (like in DiGeorge syndrome) and complex translocations that cannot be seen on a routine karyotype.
*   **[[Recombinant DNA technology and polymerase chain reaction|Polymerase Chain Reaction]] (PCR)**: Used to detect specific chromosomal translocations by identifying the fusion genes produced (e.g., BCR-ABL fusion).
*   **[[Cytogenomic Array Technology]]**: Analyzes genome-wide DNA copy number variation to detect minute amplifications or deletions.

### Quick Review Mnemonic
> **DIRTI** (To remember the major types of structural chromosomal abnormalities)
> **D** - **D**eletions
> **I** - **I**nversions
> **R** - **R**ing chromosomes
> **T** - **T**ranslocations
> **I** - **I**sochromosomes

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
