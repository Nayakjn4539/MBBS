---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 510
---

# Phenylalanine Hydroxylase

**Phenylalanine hydroxylase** (PAH) is a crucial hepatic enzyme involved in the catabolism of aromatic amino acids. It catalyzes the first and rate-limiting step in the degradation of [[Phenylalanine]], converting it into [[Tyrosine]].

#### Enzyme Characteristics and Reaction Mechanism
*   **Enzyme Class:** It belongs to the class of Mono-oxygenase enzymes (also known as mixed-function oxidases). 
*   **Location:** Predominantly found in the liver.
*   **Mechanism:** As a Mono-oxygenase, it incorporates one atom of molecular oxygen ($O_2$) directly into the para-position of the Phenylalanine benzene ring to form the hydroxyl group of Tyrosine. The other oxygen atom is reduced to form water ($H_2O$).
*   **Cofactor Requirement:** The reaction strictly requires the non-protein cofactor Tetrahydrobiopterin ($BH_4$).

> [!warning] Diagram Alert
> Flowchart showing the conversion of phenylalanine to tyrosine by phenylalanine hydroxylase, illustrating the incorporation of oxygen and the cycling of tetrahydrobiopterin to dihydrobiopterin and its regeneration by dihydrobiopterin reductase using NADPH

#### Cofactor Regeneration Cycle
During the hydroxylation reaction, Tetrahydrobiopterin ($BH_4$) acts as an electron carrier and is oxidized to Dihydrobiopterin ($BH_2$). To sustain the reaction, $BH_4$ must be continuously regenerated:
1.  **Enzyme:** Dihydrobiopterin reductase.
2.  **Reducing Equivalent:** [[NADPH]] (which is oxidized to $NADP^+$) provides the electrons needed to reduce $BH_2$ back to active $BH_4$.

#### Biochemical and Nutritional Significance
*   **Irreversibility:** The conversion of Phenylalanine to Tyrosine is strictly irreversible.
*   **Sparing Action:** Because Tyrosine is synthesized from Phenylalanine, adequate dietary intake of Tyrosine "spares" the body's requirement for Phenylalanine.
*   **Essentiality:** Normally, Tyrosine is a non-essential amino acid. However, if Phenylalanine hydroxylase is deficient, Tyrosine cannot be synthesized endogenously and becomes an [[Amino Acid|essential amino acid]].

---

### Associated Pathology: [[Phenylketonuria]] (PKU)

A deficiency in the Phenylalanine hydroxylase enzyme system leads to **Phenylketonuria (PKU)**, the most common [[Inborn errors of metabolism|inborn error of metabolism]] affecting amino acid metabolism (incidence ~1 in 10,000 births).

#### Classification of PKU

| Type | Biochemical Defect | Treatment Implications |
| :--- | :--- | :--- |
| **Classic PKU (Type I)** | Complete or near-complete deficiency of the Phenylalanine hydroxylase enzyme itself. | Requires strict restriction of dietary Phenylalanine. |
| **Non-classic PKU (Variant/Atypical)** | Deficiency in Tetrahydrobiopterin synthesis (e.g., GTP cyclohydrolase defect) or Dihydrobiopterin reductase deficiency. | Diet alone is insufficient. Requires Synthetic TH/Sapropterin dihydrochloride and neurotransmitter precursors ([[Dopamine Precursor - Levodopa\|L-DOPA]], 5-OH tryptophan). |

#### Pathogenesis and Alternative Metabolic Pathways
Because Phenylalanine cannot be converted to Tyrosine, it accumulates in the blood and tissues (Hyperphenylalaninemia). The excess Phenylalanine is diverted into a normally minor catabolic pathway:
1.  **Transamination:** Phenylalanine undergoes transamination with [[Pyruvate]] to yield Phenylpyruvate (a phenylketone).
2.  **Reduction/Decarboxylation:** Phenylpyruvate is either reduced to Phenyllactate or decarboxylated to form Phenylacetate. 
3.  **Conjugation:** Phenylacetate conjugates with [[Glutamine]] to form Phenylacetylglutamine, which is excreted in urine.

#### Clinical Features & Biochemical Basis

| Clinical Feature | Biochemical Basis |
| :--- | :--- |
| **Severe Intellectual Disability** | High Phenylalanine saturates the transporter at the [[Blood-Brain Barrier\|blood-brain barrier]], competitively inhibiting the cerebral uptake of other large neutral amino acids (like [[Tryptophan]] and Tyrosine). This impairs brain development and neurotransmitter synthesis. |
| **Musty / Mousy Odor** | Accumulation and urinary excretion of Phenylacetate. |
| **Hypopigmentation** (Fair hair, blue eyes, light skin) | High levels of Phenylalanine competitively inhibit Tyrosinase, the copper-containing enzyme required for [[Melanin]] synthesis. |
| **Seizures & Tremors** | Decreased synthesis of neurotransmitters (like [[Serotonin]] and [[Catecholamines]]). |

> **Mnemonic for PKU Features:**
> **P** - **P**ale (Hypopigmentation due to tyrosinase inhibition)
> **K** - **K**ognitive impairment (Severe intellectual disability)
> **U** - **U**npleasant odor (Mousy/musty smell from phenylacetate)

#### Diagnosis and Screening
*   **Guthrie Test:** A bacterial inhibition assay using *Bacillus subtilis*. Growth of the bacteria indicates high Phenylalanine levels.
*   **Tandem Mass Spectrometry (MS/MS):** The modern gold standard for newborn screening; detects elevated Phenylalanine with high accuracy.
*   **Ferric Chloride Test:** A qualitative urine test where the addition of ferric chloride yields a green color in the presence of Phenylpyruvate.

#### Management and Treatment
*   **Dietary Restriction:** A specialized diet strictly limiting Phenylalanine intake (avoiding high-protein foods and the artificial sweetener Aspartame, which contains phenylalanine).
*   **Supplementation:** Tyrosine must be supplemented, as it becomes an essential amino acid.
*   **Large Neutral Amino Acids (LNAAs):** Administration of LNAAs competes with Phenylalanine at the blood-brain barrier, reducing its entry into the [[central nervous system]].
*   **Pharmacotherapy:** Sapropterin dihydrochloride (Kuvan), a synthetic form of $BH_4$, is used for patients with residual PAH activity or cofactor synthesis defects.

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
