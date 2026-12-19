---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 70
---

# Glycine

### Structure and Properties of Glycine

Glycine is the simplest [[amino acid]] and plays a central role in human metabolism. 
*   **Chemical Nature:** It is a monoamino monocarboxylic acid with an aliphatic side chain consisting of only a single hydrogen atom (-H). 
*   **Optical Inactivity:** Because its alpha-carbon is attached to two hydrogen atoms, it lacks an asymmetric carbon atom. Therefore, glycine is the only protein-forming amino acid that is optically inactive.
*   **Nutritional Classification:** It is a nonessential amino acid (dispensable) as it can be readily synthesized in the human body.
*   **Metabolic Fate:** It is a purely glucogenic amino acid, meaning its carbon skeleton can be converted into [[glucose]] via [[gluconeogenesis]].
*   **Protein Conformation:** Due to its extremely small side chain, it fits into tight spaces within protein structures. It frequently induces bends in the alpha-helix and is commonly found in beta turns (β-bends).
*   **Taste:** It is sweet to the taste.

---

### Biosynthesis of Glycine

Glycine can be synthesized from multiple precursors through different metabolic routes:

1.  **From [[Serine]]:** The major pathway for synthesis is the reversible conversion of serine to glycine, catalyzed by the enzyme **serine hydroxymethyltransferase**. This reaction requires pyridoxal phosphate (PLP) and tetrahydrofolate (THFA). The beta-carbon of serine is transferred to THFA to form N5,N10-methylene THFA.
2.  **From Glyoxylate:** The enzyme **glycine aminotransferase** catalyzes the synthesis of glycine from glyoxylate, using glutamate or [[alanine]] as the amino group donor.
3.  **From [[Threonine]]:** Catalyzed by the enzyme **threonine aldolase**.
4.  **From CO2 and NH3:** Via the **glycine synthase system** (more common in invertebrates but biologically relevant).

> [!warning] Diagram Alert
> Flowchart illustrating the biosynthetic precursors of Glycine including Serine, Threonine, and Glyoxylate

---

### Catabolism of Glycine

Glycine is degraded through three main mechanisms:

1.  **Glycine Cleavage System (Major Pathway):**
    *   Located in the liver mitochondria.
    *   It is a multienzyme complex consisting of three enzymes: **glycine dehydrogenase**, **aminomethyl transferase**, and **dihydrolipoamide dehydrogenase**, plus an **H protein** (with a covalently attached dihydrolipoyl moiety).
    *   **Reaction:** Glycine + THFA + NAD⁺ → CO2 + NH3 + N5,N10-methylene THFA + NADH + H⁺.
2.  **Oxidative Deamination:** 
    *   Catalyzed by **glycine oxidase** (a flavoprotein in the liver and kidneys) to produce **glyoxylic acid** (glyoxylate). 
    *   Glyoxylate can be further oxidized to [[oxalic acid]] (oxalate) or formic acid (formate).
3.  **Conversion to Serine:** Since the reaction catalyzed by serine hydroxymethyltransferase is freely reversible, glycine can be converted back to serine, which subsequently yields [[pyruvate]].

---

### Specialized Products Derived from Glycine

Despite being simple and non-essential, glycine is incorporated into a vast array of biologically critical molecules. 

**Mnemonic for Glycine derivatives:** **"C**ats **P**urr **H**appily **G**ulping **B**ig **C**hunks"
*   **C**reatine
*   **P**urines
*   **H**eme
*   **G**lutathione
*   **B**ile salts conjugation
*   **C**ollagen

| Derivative / Product | Role of Glycine |
| :--- | :--- |
| **[[Heme]]** | Glycine condenses with succinyl-CoA to form **delta-aminolevulinic acid** (ALA), the first committed step in [[porphyrin synthesis]] and heme biosynthesis. |
| **Purine nucleotides** | The entire glycine molecule is incorporated into the purine ring, contributing to **carbon 4**, **carbon 5**, and **nitrogen 7** (C4, C5, N7). |
| **Creatine** | Synthesized from glycine, [[arginine]], and [[methionine]]. Glycine accepts the guanidino group from arginine in the kidneys to form **guanidinoacetate**, which is then methylated in the liver to form creatine. |
| **[[Glutathione]] (GSH)** | Glycine is one of the three amino acids in this crucial antioxidant tripeptide (alongside glutamate and [[cysteine]]). |
| **[[Bile acids]]** | [[Cholic acid]] and [[chenodeoxycholic acid]] are conjugated with glycine in the liver to form **glycocholic acid** and **glycochenodeoxycholic acid**. This conjugation lowers their pK, making them better detergents for lipid digestion. |
| **Collagen** | Glycine is the recurring amino acid in the collagen triple helix, appearing at every third position (repeating sequence **Gly-X-Y**). Its small size allows the tight packing of the collagen triple helix. |
| **Detoxification** | Glycine acts as a conjugating agent. It conjugates with [[benzoic acid]] (a common food preservative) to form **hippuric acid**, which is safely excreted in urine. |
| **Neurotransmitter** | It functions directly as a major **inhibitory neurotransmitter** in the brainstem and spinal cord. |

---

### Metabolic Disorders Associated with Glycine

Defects in the enzymes responsible for glycine degradation or transport lead to several inherited metabolic diseases.

| Disorder | Biochemical Defect | Clinical Features & Pathology |
| :--- | :--- | :--- |
| **[[Primary Hyperoxaluria Type I]]** | Deficiency of the peroxisomal enzyme **alanine-glyoxylate aminotransferase**. | Most common type. Failure to transaminate glyoxylate leads to its oxidation into oxalate. Results in severe **calcium oxalate urolithiasis** (kidney stones), [[nephrocalcinosis]], recurrent urinary tract infections, and early death from [[Acute renal failure\|renal failure]]. |
| **[[Primary Hyperoxaluria Type II]]** | Deficiency of **D-glycerate dehydrogenase** / **glyoxylate reductase** complex. | Leads to excessive urinary excretion of oxalate and L-glycerate. Similar but generally milder symptoms compared to Type I. |
| **Nonketotic Hyperglycinemia** (also known as Glycine Encephalopathy) | Defect in the **glycine cleavage system** in liver mitochondria. | Marked elevation of glycine in blood, urine, and cerebrospinal fluid (CSF). Presents in neonates with severe mental retardation, lethargy, [[Lower Motor Neurons\|hypotonia]], and refractory [[seizures]]. |
| **[[Glycinuria]]** | Defect in the renal tubular reabsorption mechanism for glycine. | Increased urinary excretion of glycine without elevated blood glycine levels. Can be associated with an increased tendency to form oxalate renal stones. |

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
