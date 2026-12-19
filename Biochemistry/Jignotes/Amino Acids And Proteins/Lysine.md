---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 83
---

# Lysine

#### Classification and Chemical Properties
Lysine is a standard, 20-carbon proteinogenic amino acid with distinct chemical and nutritional characteristics:
*   **Chemical Classification:** It is a **basic amino acid** containing an $\epsilon$-amino (epsilon-amino) group on its side chain, making it polar and highly hydrophilic. 
*   **Charge:** At physiologic pH, Lysine carries a net positive charge, along with [[Arginine]] and [[Histidine]].
*   **Nutritional Classification:** It is an **Essential Amino Acid** (cannot be synthesized by the human body and must be supplied in the diet). Notably, Cereal proteins are deficient in Lysine, which can lead to deficiency in strict vegetarians.
*   **Metabolic Fate:** It is classically categorized as an **exclusively Ketogenic Amino Acid** (along with [[Leucine]]) because its carbon skeleton is catabolized to Acetoacetyl-CoA and ultimately yields [[Ketone bodies]] rather than glucose. 

| Classification Type | Category |
| :--- | :--- |
| **Nutritional** | Essential Amino Acid |
| **Metabolic** | Exclusively Ketogenic Amino Acid |
| **Chemical/Polarity** | Basic, Polar, Hydrophilic |
| **Charge at physiologic pH** | Positively charged |

#### Unique Metabolic Features
Unlike most amino acids, Lysine possesses highly unique properties regarding its initial degradative steps and transamination:
*   **No Transamination:** Neither of the two amino groups in Lysine can undergo reversible transamination as the first step in catabolism. 
*   **Trypsin Specificity:** The proteolytic enzyme [[Trypsin]] specifically catalyzes the hydrolysis of peptide bonds whose carbonyl group is contributed by basic amino acids, namely Lysine and Arginine.

#### Biological Roles and Derivatives
Lysine serves as a critical structural component and precursor for several important biological molecules:
*   **Carnitine Synthesis:** Lysine, along with [[Methionine]], acts as a crucial precursor for the biosynthesis of Carnitine (required for the transport of long-chain fatty acids into mitochondria).
*   **Collagen and Elastin Structure:** 
    *   Post-translational modification converts it to **Hydroxylysine**, which is essential for the formation of covalent cross-links in Collagen. This hydroxylation requires [[Vitamin C]] (ascorbic acid).
    *   Modified lysyl residues undergo oxidative deamination by the copper-dependent enzyme **Lysyl oxidase** to form reactive aldehydes (allysine). 
    *   These cross-link to form **Desmosine**, which confers unique stretching properties to Elastin.
*   **Histone Proteins:** Histone proteins, which package DNA into nucleosomes, are highly rich in basic amino acids, specifically Lysine and Arginine.
*   **Schiff Base Formation:** The $\epsilon$-amino group of Lysine is highly reactive and participates in the formation of Schiff bases in various enzymatic and biochemical reactions.
*   **Cadaverine Production:** Bacterial putrefaction and decarboxylation of Lysine in the intestines yields the biogenic amine **Cadaverine**.
*   **Methyl Lysine:** Formed via post-translational methylation, Methyl lysine is an important component found in the muscle protein **[[Myosin]]**.

> [!warning] Diagram Alert
> Chemical structure of Lysine highlighting the epsilon-amino group and its conversion pathways to Carnitine, Cadaverine, and Hydroxylysine

#### Metabolic Disorders Involving Lysine

**1. Hyperlysinemia (Persistent Hyperlysinemia)**
*   **Biochemical Defect:** An inborn error of metabolism caused by a defect in the bifunctional enzyme **Aminoadipic semialdehyde synthase**. This enzyme normally exhibits both Lysine-alpha-ketoglutarate reductase and Saccharopine dehydrogenase activity, responsible for breaking down lysine via the intermediate Saccharopine.
*   **Clinical Features:** Marked by elevated levels of lysine in the blood and urine. Some patients may present with mental retardation.
*   **Distinguishing Feature:** Unlike urea cycle defects, Hyperlysinemia is **not** associated with [[Hyperammonemia]].

**2. [[Cystinuria]]**
*   **Biochemical Defect:** An inherited defect in the renal tubular amino acid transporter responsible for the reabsorption of dibasic amino acids.
*   **Clinical Features:** Leads to the excessive urinary excretion of the "COLA" amino acids, including Lysine. While Cystine causes kidney stones, the loss of Lysine is usually asymptomatic but detectable in the urine.

#### High-Yield Mnemonics

*   **Essential Amino Acids:** **PVT TIM HALL** 
    *   **P**henylalanine, **V**aline, **T**hreonine, **T**ryptophan, **I**soleucine, **M**ethionine, **H**istidine, **A**rginine, **L**eucine, **L**ysine. *(Alternatively: **MeTT VIL PHLY**)*.
*   **Exclusively Ketogenic Amino Acids:** **K**etogenic **L**osers
    *   **L**eucine and **L**ysine are the only two exclusively ketogenic amino acids.
*   **Amino acids excreted in Cystinuria:** **COLA**
    *   **C**ystine, **O**rnithine, **L**ysine, **A**rginine.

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
