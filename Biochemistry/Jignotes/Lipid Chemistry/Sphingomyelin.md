---
status: pending
tags: []
  [
    sphingomyelin,
    sphingolipid,
    ceramide,
    sphingomyelinase,
    Niemann-Pick_disease,
    myelin_sheath,
    lipid_rafts,
  ]
subject: Biochemistry
topic: Lipid Chemistry
up: 212
---

# Sphingomyelin

### Definition and Classification

Sphingomyelin is a complex lipid belonging to the class of **phospholipids** and the subclass of **sphingolipids**. It is unique because it is the _only_ significant `sphingophospholipid found in humans. Unlike most phospholipids in the body (which are [[glycerophospholipids]] based on a [[glycerol]] backbone), sphingomyelin uses an amino alcohol called [[sphingosine]] as its backbone and contains no sugar moiety.

### Structural Components

The structure of `sphingomyelin` is built upon a hydrophobic base and a hydrophilic polar head:

1. **Sphingosine**: An 18-carbon unsaturated amino alcohol that serves as the backbone.
2. **[[Lipids|Fatty acid]]**: A long-chain fatty acid is attached to the amino group of `sphingosine` via an **amide linkage**. This combination (Sphingosine + Fatty Acid) forms [[ceramide]].
3. **Phosphoric acid**: Attached to the primary hydroxyl group (Carbon 1) of the `sphingosine` backbone.
4. **Choline**: A nitrogenous base attached to the phosphate group.

**Summary Equation of Structure:**
`Sphingosine` + `Fatty acid` $\rightarrow$ `Ceramide`
`Ceramide` + `Phosphoric acid` + `Choline` $\rightarrow$ **Sphingomyelin**

> [!warning] Diagram Alert
> Chemical structure of sphingomyelin showing the sphingosine backbone, the amide-linked fatty acid forming ceramide, and the ester-linked phosphorylcholine head group

#### Fatty Acid Variations

The specific `fatty acid` attached to the `ceramide` varies depending on the tissue location:

- **Myelin sheath**: Contains primarily longer-chain fatty acids such as `lignoceric acid (24 carbons) and `nervonic acid (24 carbons with one double bond).
- **Gray matter** (Brain): Predominantly contains [[stearic acid]] (18 carbons).

### Location and Functions

Due to its amphipathic nature (having both hydrophilic and hydrophobic regions), `sphingomyelin` is ideally suited for cell membranes and highly specialized roles:

- **[[Examination of the Newborn#Nervous System|Nervous System]]**: Abundant in the `white matter of the brain and peripheral nerves. It acts as an electrical insulator in the `myelin sheath` surrounding nerve fibers, allowing for rapid propagation of nerve impulses.
- **Cell Membranes**: Located primarily in the outer leaflet of the [[plasma membrane]]. It is a major constituent of [[Lipid rafts and microdomains#Lipid Rafts|lipid rafts]]—specialized membrane microdomains involved in `signal transduction, [[endocytosis]], and cell recognition.
- **[[Examination of the Newborn#Respiratory System|Respiratory System]]**: Functions as a minor component of [[lung surfactant]] (alongside [[dipalmitoyl lecithin]]), helping to reduce surface tension and prevent alveolar collapse.
- **Apoptosis and Signaling**: Breakdown products of sphingomyelin (`ceramide` and `sphingosine`) serve as intracellular second messengers that regulate the cell cycle, programmed cell death ([[apoptosis]]), and inflammation.

### Biosynthesis

The synthesis of `sphingomyelin` primarily occurs in the [[Golgi apparatus]] and [[endoplasmic reticulum]]. There are two main pathways for transferring the `phosphorylcholine group to the `ceramide` molecule:

1. **From CDP-Choline**: `Ceramide` + `CDP-choline $\rightarrow$ `Sphingomyelin`+`CMP
2. **From Lecithin (Phosphatidylcholine)**: `Ceramide` + [[Phosphatidylcholine]] $\rightarrow$ `Sphingomyelin`+`Diacylglycerol

### Degradation

Sphingomyelin is continuously turned over and degraded within the [[lysosomes]] of cells (especially [[macrophages]] of the `reticuloendothelial system).

- **Step 1:** The lysosomal enzyme **sphingomyelinase** (a type of phospholipase C) cleaves off the `phosphorylcholine` group, leaving `ceramide`.
- **Step 2:** The enzyme **ceramidase** then cleaves the `ceramide` into `sphingosine` and a free `fatty acid`.

> [!warning] Diagram Alert
> Flowchart demonstrating the degradation of Sphingomyelin into Ceramide and Phosphorylcholine via sphingomyelinase, followed by the breakdown of Ceramide into Sphingosine and a Free Fatty Acid via ceramidase

### Clinical Correlations

#### 1. Niemann-Pick Disease

[[Niemann-Pick disease]] is a rare, autosomal recessive `lysosomal storage disorder (sphingolipidosis) caused by an inherited deficiency of the enzyme **acid sphingomyelinase**. This leads to the massive accumulation of `sphingomyelin`in the`liver, [[spleen]], `bone marrow, and [[central nervous system]].

| Feature                      | Type A (Infantile, Severe Form)                       | Type B (Chronic, Non-Neuropathic)               |
| :--------------------------- | :---------------------------------------------------- | :---------------------------------------------- |
| **Enzyme Activity**          | < 1% of normal activity                               | Up to 10% of normal activity                    |
| **Onset**                    | Early infancy                                         | Later childhood / Adulthood                     |
| **Neurological Involvement** | Rapid, progressive `neurodegeneration                 | Little to no `central nervous system` damage    |
| **Visceral Involvement**     | Massive [[Chronic Liver Disease\|hepatosplenomegaly]] | Enlarged `liver` and `spleen`, lung involvement |
| **Ophthalmic Sign**          | **Cherry-red spot** on the macula                     | Usually absent                                  |
| **Prognosis**                | Fatal in early childhood (by age 2-3)                 | Longer survival time, chronic course            |

- **Histopathology**: Tissue biopsy reveals lipid-laden `macrophages` with a characteristic foamy appearance. Electron microscopy shows pathognomonic **Zebra body inclusions**.
- _Mnemonic for Niemann-Pick:_ "**N**o **M**an **P**icks (Niemann-Pick) his nose with his **Sphin**ger (`Sphingomyelinase` deficiency / `Sphingomyelin` accumulation)."

#### 2. Multiple Sclerosis

[[Multiple sclerosis]] is a demyelinating disease where the `myelin sheath`is targeted by an autoimmune process. This leads to a significant loss of both`sphingomyelin`and`ethanolamine plasmalogen from the `white matter`of the`central nervous system`, resulting in impaired nerve impulse conduction.

#### 3. Fetal Lung Maturity (L/S Ratio)

The **Lecithin-Sphingomyelin ratio** (L/S ratio) in [[amniotic fluid]] is a critical clinical index for evaluating [[Acute Respiratory Distress Syndrome|fetal lung maturity]].

- Prior to 28 weeks of gestation, the fetal lung produces more `sphingomyelin` than `lecithin.
- As the lungs mature (around 32-34 weeks), `lecithin` production increases sharply while `sphingomyelin` remains relatively constant.
- An **L/S ratio $\ge$ 2.0** indicates full lung maturity and a very low risk of the newborn developing [[Respiratory Distress Syndrome]].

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
