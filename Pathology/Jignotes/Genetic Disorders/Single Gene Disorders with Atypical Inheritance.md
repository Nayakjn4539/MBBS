---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 120
---

# Single Gene Disorders with Atypical Inheritance

### [[Genetic Disorders#Trinucleotide Repeat Mutations|Trinucleotide Repeat Mutations]]

These disorders are characterized by the pathologic amplification of a sequence of three nucleotides, representing a unique class of dynamic mutations. 

*   **Pathogenesis**: The number of repeats often increases during gametogenesis, meaning the mutation is unstable.
*   **[[Single gene disorders#Anticipation|Anticipation]]**: A hallmark clinical phenomenon where the disease manifests with increasing severity and at an earlier age in successive generations.
*   **Genetic Composition**: Almost all affected sequences share the nucleotides Guanine (G) and Cytosine (C).

#### Important Examples of Trinucleotide Repeat Disorders

| Disease | Repeat Sequence | Gene/Protein | Pathophysiology |
| :--- | :--- | :--- | :--- |
| **[[Genetic Disorders\|Fragile X syndrome]]** | CGG | *FMR1* gene | Loss of function; most common inherited cause of mental retardation. |
| **[[Huntington's Disease\|Huntington disease]]** | CAG | *HTT* gene (Huntingtin) | Gain of toxic function; leads to neurodegeneration and chorea. |
| **[[Myotonic dystrophy]]** | CTG | *DMPK* gene | Abnormal RNA processing; muscle wasting and myotonia. |
| **[[Friedreich ataxia]]** | GAA | *FXN* gene (Frataxin) | Mitochondrial iron dysregulation; severe ataxia. |

> **Mnemonic for Trinucleotide Repeats:**
> **C**an't **G**et **G**ood (**CGG**) = Fragile X
> **C**an't **A**im **G**reat (**CAG**) = Huntington's
> **C**ataracts, **T**oupee, **G**onadal atrophy (**CTG**) = Myotonic Dystrophy
> **G**ait **A**lways **A**wkward (**GAA**) = Friedreich Ataxia

#### Fragile X Syndrome
*   **Genetics**: X-linked dominant inheritance with atypical features. Caused by expansion of CGG repeats in the promoter region of the **FMR1 gene**.
    *   *Normal*: 29–55 repeats.
    *   *Premutation*: 55–200 repeats (carriers; females may have premature ovarian failure, males may have ataxia/tremor).
    *   *Full Mutation*: >200 repeats (leads to gene methylation and silencing).
*   **Expansion Dynamics**: The conversion from a premutation to a full mutation occurs exclusively during **oogenesis** (maternal transmission).
*   **Clinical Features**: 
    *   Severe mental retardation (second most common genetic cause after [[Down syndrome]]).
    *   Long face with large mandible.
    *   Large, everted ears.
    *   Macroorchidism (enlarged testes) in post-pubertal males.

---

### Mitochondrial Inheritance

Mitochondrial disorders result from mutations in **[[mitochondrial DNA]]** (mtDNA), which is entirely distinct from nuclear DNA. 

*   **Maternal Inheritance**: Ova contain numerous mitochondria, whereas spermatozoa contain very few (which are degraded after fertilization). Thus, an affected mother transmits the mutation to *all* her offspring (both male and female), but an affected father transmits it to *none*.
*   **Heteroplasmy**: A single cell contains hundreds of mitochondria. The co-existence of both mutated and wild-type mtDNA within the same cell or individual is called heteroplasmy. The severity of the disease depends on the proportion of mutated mitochondria.
*   **Target Organs**: Tissues highly dependent on [[Oxidative Phosphorylation|oxidative phosphorylation]] are most severely affected (e.g., [[central nervous system]], skeletal muscle, [[cardiac muscle]], and eyes).

> [!warning] Diagram Alert
> Pedigree chart demonstrating exclusively maternal transmission of the trait, where all children of an affected mother are affected, but no children of an affected father are affected

#### Examples of Mitochondrial Disorders
*   **[[Leber hereditary optic neuropathy]] (LHON)**: Bilateral loss of central vision, cardiac conduction defects, and neurologic aberrations.
*   **MELAS**: Mitochondrial Encephalomyopathy, Lactic Acidosis, and Stroke-like episodes.
*   **Leigh syndrome**: Subacute necrotizing encephalomyelopathy.
*   **Kearns-Sayre syndrome**: Chronic progressive external ophthalmoplegia (CPEO).

---

### Genomic Imprinting

Normally, humans inherit two working copies of every autosomal gene (one from each parent). However, in **genomic imprinting**, certain genes undergo epigenetic silencing (via DNA methylation) during gametogenesis. 
*   For an imprinted gene, only **one functional parental allele** exists in the individual.
*   If the single active (unimprinted) allele is lost via deletion or mutation, it leads to a genetic disorder.

#### Classic Imprinting Disorders: Chromosome 15q12

The best-characterized examples involve microdeletions of the chromosomal region **15q12**. The clinical phenotype completely depends on whether the deletion was inherited from the father or the mother.

| Feature | [[Prader-Willi Syndrome]] | [[Angelman Syndrome]] |
| :--- | :--- | :--- |
| **Genetic Defect** | Microdeletion of **paternal** chromosome 15q12 | Microdeletion of **maternal** chromosome 15q12 |
| **Imprinted (Silenced) Allele** | Maternal allele | Paternal allele |
| **Gene Implicated** | *SNRPN* gene | *UBE3A* gene |
| **Clinical Presentation** | Mental retardation, hypotonia, short stature, hyperphagia leading to severe obesity, small hands/feet, [[Erectile Dysfunction\|hypogonadism]]. | Mental retardation, microcephaly, ataxia, seizures, inappropriate laughter ("happy puppet syndrome"). |

> **Mnemonic for Imprinting Disorders:**
> **P**rader-Willi = **P**aternal Deletion (Maternal is imprinted/silent)
> **M**aternal Deletion = Angel**M**an (Paternal is imprinted/silent)

---

### Gonadal Mosaicism

**Gonadal mosaicism** (or germline mosaicism) is a phenomenon where a mutation occurs post-zygotically, specifically during the early embryonic development of the parents' germ cells.

*   **Mechanism**: The parent is phenotypically entirely normal because their somatic cells do not carry the mutation. However, a portion of their germ cells (sperm or ova) carries the mutant allele.
*   **Clinical Consequence**: This leads to a scenario where completely normal parents can have multiple children affected by an autosomal dominant disorder or X-linked disorder. 
*   **Key Implication**: When two or more siblings are affected by a dominant disorder but neither parent exhibits the disease, gonadal mosaicism must be strongly suspected over a simple spontaneous *de novo* mutation.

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
