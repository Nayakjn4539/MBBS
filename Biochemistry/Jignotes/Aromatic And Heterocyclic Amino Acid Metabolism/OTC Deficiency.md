---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 531
---

# OTC Deficiency

### Ornithine Transcarbamylase (OTC) Deficiency (Hyperammonemia Type II)

Ornithine transcarbamylase (OTC) deficiency, also classified as Hyperammonemia Type II, is the most common urea cycle disorder. 

#### Genetics and Inheritance
*   **Inheritance Pattern:** It exhibits X-linked partially dominant inheritance (often described functionally as X-linked recessive in board exams). 
*   **High-Yield Note:** This is unique, as **all other urea cycle disorders** are inherited in an [[Autosomal Recessive]] manner.
*   Primarily affects males with severe presentation, though female carriers can be symptomatic depending on X-chromosome inactivation (lyonization).

> [!warning] Diagram Alert
> Flowchart demonstrating the normal urea cycle steps inside the mitochondria versus the cytoplasm, highlighting the OTC block and the alternate shunting of carbamoyl phosphate into the pyrimidine synthesis pathway.

#### Biochemical Defect and Pathophysiology
The defect lies in the mitochondrial enzyme [[Urea Cycle|Ornithine transcarbamoylase]], which normally catalyzes the combination of carbamoyl phosphate and ornithine to form citrulline.

1.  **Block in Urea Cycle:** Lack of OTC leads to the inability to clear nitrogen, causing the accumulation of ammonia ([[Hyperammonemia]]). 
2.  **Shunting to Pyrimidine Pathway:** The unutilized carbamoyl phosphate accumulates in the [[mitochondria]] and spills over into the [[cytoplasm]].
3.  **Accumulation of Orotic Acid:** In the cytoplasm, carbamoyl phosphate enters the pyrimidine synthesis pathway. This excess precursor drives the overproduction of pyrimidine intermediates, specifically leading to the massive accumulation of orotic acid and uracil.
4.  **Glutamine Elevation:** To buffer the toxic free ammonia, the body increases the synthesis of [[glutamine]] from glutamate, depleting alpha-ketoglutarate and disrupting the [[Citric Acid Cycle|TCA cycle]] in the brain, leading to cerebral edema.

#### Clinical Features
Presentation typically occurs in the neonatal period but can present later in milder defects or in female carriers during metabolic stress.
*   **Neonatal Onset:** Feeding difficulties, [[failure to thrive]], lethargy, convulsions, and rapidly progressing to [[coma]].
*   **Neurological Signs:** Encephalopathy and confusion due to ammonia toxicity.
*   **Respiratory Signs:** Tachypnea leading to central [[respiratory alkalosis]] (driven by hyperammonemia stimulating the respiratory center).
*   **Urinary Signs:** Precipitation of orotate can cause the appearance of pink colored gravel or urinary stones in the diaper/urine.

#### Laboratory Diagnosis
Diagnosis relies on evaluating blood and urine for specific metabolic intermediates.

| Parameter | Finding in OTC Deficiency | Pathophysiologic Reason |
| :--- | :--- | :--- |
| **Blood Ammonia** | Markedly Elevated | Failure of the [[Urea Cycle\|urea cycle]] to detoxify ammonia into urea. |
| **Plasma Glutamine** | Markedly Elevated | Ammonia is buffered by conversion into glutamine. |
| **Plasma Alanine** | Elevated | Backup of nitrogen transport from muscles. |
| **Plasma Citrulline** | Low or Absent | Product immediately downstream of the missing OTC enzyme. |
| **Plasma Arginine** | Low | Downstream product; becomes an essential amino acid. |
| **Urine Orotic Acid** | Markedly Elevated | Shunting of carbamoyl phosphate into pyrimidine synthesis. |
| **Urine Uracil** | Elevated | Pyrimidine synthesis intermediate buildup. |
| **Blood pH** | Alkaline | Hyperventilation causing respiratory alkalosis. |

*Diagnostic differentiation:* Primary Orotic aciduria (UMP synthase deficiency) also presents with high orotic acid but has **normal ammonia levels** and **megaloblastic anemia**. OTC deficiency has **high ammonia** and **no megaloblastic anemia**.

#### Management
The goal of treatment is to urgently reduce ammonia levels and provide alternative pathways for nitrogen excretion.

*   **Acute Management:** [[Dialysis]] (hemodialysis) is used to rapidly clear ammonia from the blood during a comatose or severe state.
*   **Alternative Nitrogen Excretion:** Administration of nitrogen scavenger drugs such as sodium benzoate, phenylacetate, and phenylbutyrate. These compounds conjugate with endogenous amino acids (glycine and glutamine) to form water-soluble products that are excreted by the kidneys.
*   **Arginine Supplementation:** [[Arginine]] becomes an essential amino acid in these patients and is administered intravenously (e.g., arginine chloride) to help drive any residual urea cycle activity and provide necessary substrates for protein synthesis.
*   **Dietary Modification:** Strict lifelong protein restricted diet to minimize nitrogen load.

> **Mnemonic:** **O.T.C.** Deficiency Features
> **O** - **O**rotic acid in urine (and **O**nly **X**-linked urea cycle disorder)
> **T** - **T**achypnea (Respiratory Alkalosis) and **T**oxic ammonia levels
> **C** - **C**itrulline is low / **C**oma (Encephalopathy)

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
