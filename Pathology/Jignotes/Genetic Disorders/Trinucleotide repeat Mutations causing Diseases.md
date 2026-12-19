---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 121
---

# Trinucleotide repeat Mutations causing Diseases


Trinucleotide repeat mutations belong to a special category of genetic anomalies characterized by the pathologic amplification of a sequence of three nucleotides. These repeats typically share the nucleotides guanine (G) and cytosine (C) and are notoriously unstable. 

### Pathogenesis and The Phenomenon of Anticipation
The most distinctive feature of trinucleotide repeat mutations is their dynamic nature. The number of repeats can fluctuate and significantly increase during gametogenesis. 

*   **[[Single gene disorders#Anticipation|Anticipation]] (or Sherman paradox):** This is a clinical phenomenon where the severity of the disease increases, and the age of onset decreases, in successive generations. This occurs because the number of trinucleotide repeats expands exponentially as the gene is passed from parent to offspring.
*   **Threshold Effect:** In normal individuals, the repeat sequences are fixed and small in number. The disease only manifests when the repeat expansion crosses a specific numerical threshold.

> [!warning] Diagram Alert
> flowchart showing normal repeat number expanding to a premutation state, and then expanding massively during gametogenesis to a full mutation in the offspring

### Classification Based on Mutation Site
The pathogenic mechanisms heavily depend on whether the expansion occurs in a noncoding or coding region of the affected gene.

#### 1. Expansions Affecting Noncoding Regions
These mutations typically occur in the 5' or 3' untranslated regions (UTRs) or introns. 
*   **Mechanism:** They generally lead to a **loss of function** of the gene product due to transcriptional silencing, or they may produce toxic RNAs that disrupt normal cellular functions.
*   **Examples:** [[Genetic Disorders|Fragile X syndrome]], [[Friedreich ataxia]], and [[Myotonic dystrophy]].

#### 2. Expansions Affecting Coding Regions
These mutations occur within the exons.
*   **Mechanism:** Typically involve **CAG repeats** which code for the amino acid glutamine, resulting in the formation of polyglutamine tracts within the encoded protein. 
*   **Pathology:** This leads to a **toxic gain of function**. The abnormal proteins tend to misfold, aggregate, and accumulate as large intranuclear inclusions. These aggregates can suppress transcription, cause mitochondrial dysfunction, trigger the unfolded protein response, and ultimately induce cellular [[apoptosis]].
*   **Examples:** [[Huntington's Disease|Huntington disease]], Spinobulbar muscular atrophy (Kennedy disease), and various Spinocerebellar ataxias.

---

### Major Trinucleotide Repeat Disorders

The "Big Four" trinucleotide repeat disorders are highly tested and clinically significant. All currently known disorders in this category are associated with neurodegenerative or neuromuscular changes.

| Disease | Gene | Repeat Sequence | Affected Region | Clinical Hallmark |
| :--- | :--- | :--- | :--- | :--- |
| **Huntington disease** | *HTT* (Huntingtin) | CAG | Coding (Exon) | Progressive neurodegeneration, chorea |
| **Myotonic dystrophy** | *DMPK* | CTG | Noncoding (3' UTR) | Muscle wasting, cataracts, myotonia |
| **Fragile X syndrome** | *FMR1* | CGG | Noncoding (5' UTR) | Intellectual disability, characteristic facies |
| **Friedreich ataxia** | *FXN* (Frataxin) | GAA | Noncoding (Intron) | Ataxia, hypertrophic cardiomyopathy |

> **Easy-to-Remember Mnemonic for the "Big Four" Repeats:**
> *   **Huntington's:** **C**an't **A**im **G**reat (CAG) - *Refers to the chorea/movement disorder.*
> *   **Myotonic Dystrophy:** **C**ataracts, **T**oupee (early balding), **G**onadal atrophy (CTG).
> *   **Fragile X:** **C**hin and **G**iant **G**onads (CGG) - *Refers to prominent jaw and macroorchidism.*
> *   **Friedreich Ataxia:** **G**ait **A**lways **A**wkward (GAA) - *Refers to the severe ataxia.*

---

### Deep Dive: Fragile X Syndrome (FXS)

Fragile X syndrome is the prototypical trinucleotide repeat disorder and the second most common genetic cause of mental retardation (after [[Down syndrome]]).

#### Genetics and Pathogenesis
*   **Inheritance:** X-linked recessive disorder (predominantly affects males; females are usually carriers but can be mildly affected due to unfavorable lyonization).
*   **Gene:** Involves the FMR1 gene (Familial Mental Retardation 1) located at chromosome Xq27.3.
*   **Protein:** Encodes FMR-1 protein (FMRP), a translation regulator critical for normal synaptic plasticity.
*   **Mechanism:** Expansion of **CGG repeats** in the 5' untranslated region leads to DNA methylation and transcriptional silencing of the *FMR1* gene.

#### The "Premutation" Concept
The expansion of the CGG repeat in FXS follows a highly specific, step-wise pattern during transmission:
1.  **Normal Individuals:** 6 to 55 CGG repeats.
2.  **Premutation (Carrier state):** 55 to 200 CGG repeats. 
    *   Carriers are generally unaffected by the classic syndrome but may develop fragile X-associated tremor/ataxia syndrome or primary ovarian failure.
3.  **Full Mutation (Disease state):** >200 (up to 4000) CGG repeats. 
    *   Conversion from a premutation to a full mutation *only* occurs during [[oogenesis]] (when passed from a carrier female to her offspring), not during spermatogenesis. 

#### Clinical Features of Fragile X Syndrome
Patients present with a distinct physical and cognitive profile:
*   **Cognitive/Neurological:** Severe mental retardation, autism spectrum behaviors, seizures.
*   **Craniofacial:** Long face, large mandible, large everted ears.
*   **Genitourinary:** Macroorchidism (enlarged testes) which is a highly characteristic feature presenting post-puberty.
*   **Cytogenetics:** When patient cells are cultured in a folate-deficient medium, the X chromosome appears to have a constriction or "fragile" site on its long arm (hence the name).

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
