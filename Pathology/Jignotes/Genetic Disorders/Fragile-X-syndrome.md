---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 122
---

# Fragile-X-syndrome

### Genetics and Inheritance
[[Genetic Disorders|Fragile X syndrome]] is a prototypic trinucleotide-repeat mutation disorder and the second most common genetic cause of mental retardation after [[Down syndrome]]. 
*   **Inheritance Pattern:** It is an X-linked recessive disorder predominantly affecting males, though females are usually carriers. However, it exhibits an unusual inheritance pattern due to the dynamic nature of the mutation.
*   **Gene Involved:** It results from a mutation in the FMR1 gene (Familial Mental Retardation 1) located on the long arm of the [[Abnormal sex chromosome Constitutions|X chromosome]] at the specific locus Xq27.3.
*   **Mutation Type:** The disease is characterized by an abnormal expansion of CGG repeats in the 5' untranslated region of the FMR1 gene.

> [!warning] Diagram Alert
> Flowchart illustrating the expansion of CGG repeats in the FMR1 gene across generations, specifically highlighting amplification during oogenesis but not spermatogenesis

### Pathogenesis
The pathology of Fragile X syndrome is rooted in the loss of function of the fragile X mental retardation protein (FMRP).
1.  **Normal Function of FMRP:** FMRP normally acts as a translation regulator. At synaptic junctions, it suppresses protein synthesis from bound mRNAs in response to signaling through metabotropic glutamate receptors.
2.  **Consequence of Mutation:** The massive expansion of CGG repeats prevents normal expression of the FMR1 gene.
3.  **Neurological Impact:** A reduction or absence of FMRP leads to increased, unregulated translation of mRNAs at the synapses. This causes a loss of synaptic plasticity (the ability of synapses to adapt to signals), which is fundamentally essential for learning and memory. 

### Repeat Thresholds and Anticipation
A defining feature of trinucleotide-repeat mutations is that they are "dynamic," meaning the degree of amplification changes during gametogenesis. The number of CGG repeats categorizes the severity of the disease:

| Genetic Status | Number of CGG Repeats | Clinical Phenotype |
| :--- | :--- | :--- |
| **Normal** | 6 to 55 (Average: 29) | Phenotypically normal |
| **Premutation** | 55 to 200 | Carrier state (normal transmitting males and carrier females); risk of specific adult-onset syndromes |
| **Full Mutation** | 200 to 4000 | Affected with Fragile X syndrome |

*   **Amplification Dynamics:** The expansion of a premutation to a full mutation occurs exclusively during [[oogenesis]] (when passed by a carrier female) and not during [[spermatogenesis]] (when passed by a transmitting male). 
*   **Anticipation:** This mechanism explains the phenomenon of [[Single gene disorders#Anticipation|anticipation]], where the likelihood and severity of [[Somatotropes|intellectual disability]] increase in successive generations (e.g., grandsons of a transmitting male are at higher risk than his brothers).

### Clinical Features of Full Mutation
Patients with the full mutation (>200 repeats) exhibit a characteristic clinical triad:
*   **Mental Retardation:** Severe intellectual disability and impaired cognitive development.
*   **Neuropsychiatric Conditions:** High prevalence of [[autism spectrum disorders]].
*   **Physical Traits:** 
    *   Macroorchidism (abnormally large testes), which is the most characteristic physical finding, seen in up to 90% of postpubertal affected males.
    *   Large head.
    *   Large, everted ears.
    *   Large [[mandible]].

**Mnemonic to remember clinical features:**
**MACRO**
*   **M**ental retardation (2nd most common genetic cause)
*   **A**utism spectrum disorders
*   **C**GG repeats in the FMR1 gene
*   **R**emarkably large head, ears, and mandible
*   **O**rchidism (Macroorchidism)

### Premutation Carrier Syndromes
Initially thought to be asymptomatic, carriers of the premutation (55–200 repeats) can suffer from disorders due to a "toxic gain-of-function" mechanism rather than a loss of FMRP.
*   **Fragile X-associated primary ovarian failure:** Occurs in approximately 20% of carrier females. Manifests as menstrual irregularities, decreased fertility, elevated FSH levels, and premature [[menopause]] (before the age of 40).
*   **Fragile X-associated tremor/ataxia syndrome:** Affects approximately 50% of transmitting males in their sixth decade of life. It is a progressive neurodegenerative syndrome characterized by intention tremors, [[cerebellar ataxia]], and progression to parkinsonism.

### Laboratory Diagnosis
*   **Cytogenetic Analysis:** Historically, when patient cells were cultured in a folate-deficient media, a distinct constriction, unstained region, or discontinuity became visible on the long arm of the X chromosome (hence the name "Fragile X").
*   **Molecular Diagnosis:** The current method of choice involves identifying the exact number of repeats using [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) and Southern blot analysis. [[PCR]] determines the size of the CGG repeats for normal and premutation sizes, while Southern blot analysis utilizes enzymes to cut DNA and probes to confirm large full mutations.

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
