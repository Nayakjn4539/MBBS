---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 765
---

# Mosaicism

### Mosaicism and Non-Classic Inheritance

Mosaicism is a genetic phenomenon that represents a direct violation of classic Mendelian inheritance principles. It is defined as a single gene disorder displaying a non-classic inheritance pattern, wherein an individual possesses two or more genetically distinct cell lines originating from a single zygote. 

#### Mechanism of Formation
*   **New mutation:** The sudden, unexpected occurrence of a genetic condition due to a localized alteration in a [[Gene|gene]] is termed a new mutation.
*   **Timing of Mutation:** These mutations uniquely occur **post-zygotically** (after the fertilization and formation of the zygote) during early embryonic cell division. 
*   Because the post-zygotic mutation happens after the single-cell stage, only a specific subset or lineage of the individual's cells will carry the mutation, leading to a "mosaic" pattern.

> [!warning] Diagram Alert
> flowchart showing a single zygote dividing with a post-zygotic mutation occurring in one specific cell lineage resulting in a mosaic individual with two genetically different cell populations

#### [[Gonadal mosaicism]] (Germline Mosaicism)
Gonadal mosaicism is a highly tested and clinically significant presentation of mosaicism that confounds standard pedigree analysis. 

**Key Characteristics:**
*   **Parental Phenotype:** The parents are completely phenotypically normal parents (they do not show any clinical signs of the disease because their somatic cells are largely unaffected).
*   **Offspring Presentation:** Despite being healthy, these phenotypically normal parents have **more than one affected child** with the exact same autosomal dominant disorder.
*   **Pathogenesis:** The new mutation occurred early enough in the parent's embryonic development to populate the germline precursor cells (the gonads/sperm/ova) but spared the somatic cells. Therefore, the parent silently carries the mutated allele exclusively in their gametes and can unexpectedly pass it on to multiple offspring.

#### Diagnostic Pedigree Interpretation
When evaluating a family tree for genetic disorders, distinguishing between a simple *de novo* (new) mutation and gonadal mosaicism relies heavily on the offspring count and parental phenotype.

| Inheritance Scenario | Parental Phenotype | Affected Offspring | Mechanism |
| :--- | :--- | :--- | :--- |
| **Classic Autosomal Dominant Disorder** | One parent is overtly affected | 50% chance per child | Mutated allele passed down via classic Mendelian inheritance. |
| **Simple New Mutation** | Phenotypically normal parents | **Only ONE** affected child | A spontaneous post-zygotic mutation occurred in that specific child alone. |
| **Gonadal mosaicism** | Phenotypically normal parents | **MORE THAN ONE** affected child | The mutation is hidden in a portion of the parent's germ cells, establishing a non-classic inheritance pattern. |

**Mnemonic:**
To easily remember the concept and clinical presentation of Gonadal Mosaicism, think ***"Hidden Seeds, Multiple Weeds"***:
*   *Hidden Seeds:* The post-zygotic mutation is hidden only in the gonads (germline) of a normal-looking parent.
*   *Multiple Weeds:* It unexpectedly sprouts up in *multiple* affected children presenting with an autosomal dominant disorder.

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
