---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 507
---
# Biogenic Amine

### Biogenic Amines: Biosynthesis and Functions

Biogenic amines are basic, nitrogen-containing compounds synthesized primarily through the enzymatic decarboxylation of [[amino acids]]. These molecules possess diverse biological functions, acting as neurotransmitters, Functional Organization Of The Human Body And Control Of Internal Environment, and mediators of [[inflammation]] and allergic reactions.

#### Mechanism of Synthesis
The formation of biogenic amines is a ubiquitous reaction occurring in the liver, [[kidney]], brain, and by the action of microorganisms in the intestinal tract (intestinal putrefaction). 
*   **Enzyme:** Decarboxylase (removes $CO_2$ from the carboxyl group of the [[amino acid]]).
*   **Coenzyme:** Pyridoxal phosphate (PLP), the active form of [[Vitamin B6]].

> [!warning] Diagram Alert
> Flowchart showing an amino acid undergoing decarboxylation via PLP-dependent decarboxylase to form a biogenic amine and carbon dioxide

#### Major Amino Acids and Their Corresponding Biogenic Amines
The table below summarizes the key amino acids and the specific biogenic amines generated upon their decarboxylation:

| Precursor Amino Acid | Biogenic Amine | Key Function / Note |
| :--- | :--- | :--- |
| **[[Histidine]]** | [[Histamine]] | Mediates allergic responses, stimulates gastric acid |
| **[[Glutamic acid]]** | Gamma Amino Butyric Acid ([[Gamma-Aminobutyric Acid\|GABA]]) | Major inhibitory neurotransmitter in the brain |
| **[[Tyrosine]]** | Tyramine / [[Dopamine Precursor - Levodopa\|Dopamine]] | Vasoactive amine / Precursor to catecholamines |
| **[[Tryptophan]]** | Tryptamine / [[Serotonin]] | Vasoactive amine / Neurotransmitter, mood elevator |
| **[[Lysine]]** | Cadaverine | Product of bacterial putrefaction |
| **[[Serine]]** | Ethanolamine | Precursor for phospholipid synthesis (e.g., cephalin) |
| **[[Cysteine]]** | Betamercaptoethanolamine | Component of Coenzyme A |
| **Ornithine** | [[Putrescine]] | Precursor for polyamine synthesis |
| **[[Arginine]]** | Agmatine | Neurotransmitter properties, potential antihypertensive |

> **Mnemonic:** To remember the unique pairs:
> * **L**ysine $\rightarrow$ **C**adaverine (**L**ifeless **C**adavers)
> * **S**erine $\rightarrow$ **E**thanolamine (**S**weet **E**thanol)
> * **C**ysteine $\rightarrow$ **M**ercaptoethanolamine (**C**ontains **M**ercaptan)

#### Detailed Clinical and Metabolic Significance

**1. Gamma Amino Butyric Acid (GABA)**
*   **Synthesis:** Formed by the irreversible decarboxylation of glutamate by the enzyme glutamate decarboxylase (requiring PLP).
*   **Function:** Serves as the principal inhibitory [[Neurotransmitter Exocytosis|neurotransmitter]] in the [[central nervous system]]. 
*   **Clinical relevance:** Low levels of GABA lead to convulsions. It is metabolized via the GABA shunt, which acts as a bypass in the [[Citric Acid Cycle|TCA cycle]].

**2. Histamine**
*   **Synthesis:** Produced by the decarboxylation of histidine. 
*   **Function:** A powerful vasodilator, it plays a central role in allergic reactions and stimulates the secretion of gastric acid and enzymes.
*   **Degradation:** Primarily catabolized in the liver by methylation to N-methyl histamine (using [[S-adenosylmethionine]] as the methyl donor) followed by oxidation, leading to urinary excretion as N-methyl-beta-imidazole acetate.

**3. [[Polyamines]]**
*   **Components:** Include putrescine, [[spermidine]], and [[spermine]]. 
*   **Synthesis:** Ornithine undergoes decarboxylation to form putrescine. The synthesis of higher polyamines (spermidine and spermine) requires the addition of aminopropyl groups donated by active [[methionine]] (S-adenosylmethionine).
*   **Function:** Possess multiple amino groups and are involved in cell proliferation and growth.

**4. Serotonin (5-Hydroxytryptamine / 5-HT)**
*   **Synthesis:** Derived from tryptophan via 5-hydroxytryptophan intermediate.
*   **Function:** Synthesized in argentaffin cells of the intestine, brain, and platelets. Acts as a mood elevator, regulates intestinal motility, and is a potent vasoconstrictor. 
*   **Degradation:** Catabolized to 5-hydroxyindole acetic acid ([[5-Hydroxyindoleacetic Acid|5-HIAA]]), which is excreted in the urine. Elevated in [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]].

**5. [[Catecholamines]]**
*   **Synthesis:** DOPA (3,4-dihydroxyphenylalanine), derived from tyrosine, undergoes decarboxylation to form dopamine. Dopamine is subsequently hydroxylated to [[norepinephrine]], which can be methylated to [[epinephrine]].
*   **Function:** Crucial neurotransmitters and "fight or flight" hormones from the [[adrenal medulla]].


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
