---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 518
---


# Phenylketonuria (PKU)

Phenylketonuria (PKU) is the most common clinically encountered inborn error of amino acid metabolism. It primarily affects the catabolic pathway of the aromatic, essential amino acid [[phenylalanine]].

### Etiology and Genetics
* **Inheritance:** Autosomal recessive.
* **Incidence:** Occurs in approximately 1 in 10,000 to 15,000 live births (in India, approximately 1 in 25,000).
* **Primary Defect:** Deficiency of the hepatic enzyme [[phenylalanine hydroxylase]] (PAH), which normally converts phenylalanine to [[tyrosine]].
* **Coenzyme Requirement:** Tetrahydrobiopterin (BH4) is an essential coenzyme for this reaction, along with molecular oxygen.

> [!warning] Diagram Alert
> flowchart showing the normal conversion of phenylalanine to tyrosine by phenylalanine hydroxylase and the alternative pathways opened in PKU leading to phenylpyruvate, phenyllactate, and phenylacetate

### Biochemical Pathogenesis
Because phenylalanine cannot be converted to tyrosine via the normal metabolic route, it accumulates in the blood and tissues (hyperphenylalaninemia). Consequently, minor alternative metabolic pathways become highly prominent:
1. **Transamination:** Phenylalanine undergoes transamination to form phenylpyruvate (a phenylketone).
2. **Reduction:** Phenylpyruvate is reduced to form phenyllactate.
3. **Decarboxylation/Oxidation:** Phenylpyruvate is converted into phenylacetate.
4. **Conjugation:** Phenylacetate conjugates with glutamine to form phenylacetylglutamine, which is excreted in the urine. 

*Because tyrosine is not synthesized from phenylalanine in these patients, it becomes an [[Amino Acid|essential amino acid]] that must be supplied in the diet.*

### Classification of PKU
PKU is broadly classified into classical and non-classical (atypical) variants based on the specific biochemical defect.

| Type | Condition | Enzyme/Biochemical Defect |
| :--- | :--- | :--- |
| **Type I** | Classic PKU | Deficiency of phenylalanine hydroxylase |
| **Type II & III** | Atypical PKU | Defect in dihydrobiopterin reductase |
| **Type IV & V** | Atypical PKU | Defect in tetrahydrobiopterin synthesis (e.g., 6-pyruvoyltetrahydropterin synthase or GTP cyclohydrolase) |

*Note: In types II-V, the deficiency of BH4 indirectly impairs PAH activity, as well as tyrosine hydroxylase and tryptophan hydroxylase, causing severe neurotransmitter deficiencies.*

### Clinical Features
Infants are typically normal at birth but develop manifestations gradually if left untreated.

* **Neurological Manifestations:** 
  * Profound [[Somatotropes|intellectual disability]] (IQ rarely > 50 in untreated cases).
  * Developmental delay, microcephaly, seizures, tremors, and hyperactivity with autistic behaviors.
  * *Biochemical Basis:* High blood levels of phenylalanine saturate the transporter systems at the Blood-Brain Barrier. This competitively inhibits the cerebral uptake of other large neutral amino acids (like tyrosine and [[tryptophan]]), depriving the brain of precursors needed for neurotransmitter synthesis.
* **Hypopigmentation:**
  * Patients typically exhibit fair hair, light skin, and blue eyes.
  * *Biochemical Basis:* Excess phenylalanine competitively inhibits tyrosinase, the copper-containing enzyme required for the synthesis of the pigment [[melanin]] from tyrosine.
* **Characteristic Odor:**
  * Patients emit a characteristic musty, mousy, or barmy body and urine odor.
  * *Biochemical Basis:* Driven by the accumulation and excretion of phenylacetic acid (phenylacetate).

> **Mnemonic to remember PKU features: P-K-U**
> **P**ale (Hypopigmentation due to inhibited melanin synthesis)
> **K**ognitive impairment (Intellectual disability & seizures)
> **U**npleasant odor (Mousy/musty smell from phenylacetate)

### Maternal Phenylketonuria
Females with PKU who reach childbearing age must strictly adhere to a low-phenylalanine diet before and during pregnancy. Elevated maternal phenylalanine levels are highly teratogenic to the developing fetus, leading to [[Congenital Toxoplasmosis|microcephaly]], cardiac defects, severe intellectual disability, and possible death *in utero*, even if the fetus is merely heterozygous for the trait.

### Laboratory Diagnosis
1. **Tandem Mass Spectrometry (MS/MS):** The current gold standard for newborn screening. It accurately detects hyperphenylalaninemia using blood obtained from a heel prick.
2. **Guthrie Test:** A rapid bacterial inhibition assay using spores of *Bacillus subtilis*. The bacteria require phenylalanine to grow, so growth on the agar plate indicates high blood phenylalanine levels.
3. **Ferric Chloride Test:** A non-specific urine test. The addition of ferric chloride to urine containing phenylpyruvate yields a characteristic green color. 
4. **Blood Phenylalanine Levels:** Normal levels are 1–2 mg/dL. In classical PKU, levels frequently exceed 20 mg/dL.
5. **Additional Tests for Atypical PKU:** Measurement of neopterin and biopterin, or BH4 loading tests, are used to differentiate classical PKU from BH4 synthesis/recycling defects.

### Management and Treatment
Early diagnosis and intervention (within the first 7–10 days of life) are critical to preventing irreversible neurological damage.
* **Dietary Restriction:** A lifelong synthetic diet restricted in phenylalanine is the mainstay of treatment. Natural proteins must be strictly curtailed.
* **Tyrosine Supplementation:** Because the conversion pathway is blocked, tyrosine must be adequately supplied in the diet.
* **Avoidance of Aspartame:** Patients must strictly avoid the artificial sweetener aspartame, which is a dipeptide containing phenylalanine and [[aspartic acid]].
* **Large Neutral Amino Acids (LNAAs):** Administration of LNAAs is an adjunctive therapy. They compete with phenylalanine for transport across the blood-brain barrier, reducing its toxic accumulation in the brain.
* **Pharmacotherapy:** Sapropterin dihydrochloride (Kuvan), a synthetic form of BH4, is approved for patients who have residual PAH activity that is responsive to cofactor supplementation.
* **Management of Atypical PKU:** Requires BH4 supplementation alongside replacement therapy with [[Dopamine Precursor - Levodopa|L-DOPA]] and 5-hydroxytryptophan to restore neurotransmitter levels (dopamine, norepinephrine, serotonin), as merely restricting phenylalanine will not reverse the CNS deficits.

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
