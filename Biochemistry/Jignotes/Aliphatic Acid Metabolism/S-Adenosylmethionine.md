---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 506
---
# S-Adenosylmethionine

### S-Adenosylmethionine (SAM)

S-Adenosylmethionine (often abbreviated as **SAM** or **AdoMet**) is the highly active, principal methyl group donor in the human body. It participates widely in [[one-carbon metabolism]] through [[transmethylation reactions]] and is critical for the synthesis of various specialized physiological compounds. 

#### Biosynthesis of SAM (Activation of Methionine)
Before [[Methionine]] can donate its methyl group, it must be activated into S-Adenosylmethionine. 
*   **Enzyme:** Methionine adenosyltransferase (MAT)
*   **Requirements:** [[Adenosine Triphosphate|ATP]], [[Magnesium]] (MgÂ²âº), and [[Glutathione]] (GSH).
*   **Mechanism:** ATP donates its entire adenosyl moiety to the sulfur atom of methionine. This creates a high-energy sulfonium ion bond (thioether linkage), making the methyl group highly labile and easily transferable to acceptor molecules.
*   **Byproducts:** Orthophosphate (Pi) and Pyrophosphate (PPi) are released.
*   **Isoenzymes:** MAT-I and MAT-III are located in the liver, while MAT-II is found in extrahepatic tissues.

> [!warning] Diagram Alert
> The S-Adenosylmethionine (SAM) cycle showing the activation of methionine by ATP, transmethylation, conversion to SAH, then to homocysteine, and finally remethylation back to methionine

#### Transmethylation Reactions
Once activated, the labile methyl group of SAM is transferred to various acceptor molecules by specific **methyltransferase enzymes**.

| Methyl Acceptor | Methylated Product | Biological Role of Product |
| :--- | :--- | :--- |
| Guanidoacetate | Creatine | Important for [[Creatine phosphate]] synthesis (muscle energy store) |
| [[Norepinephrine]] | [[Epinephrine]] | Principal medullary catecholamine hormone |
| [[Phosphatidylethanolamine]] (Cephalin) | [[Phosphatidylcholine]] (Lecithin) | Major membrane phospholipid and lung surfactant |
| N-Acetylserotonin | [[Melatonin]] | Regulates the circadian rhythm/sleep-wake cycle |
| [[DNA]] and RNA | Methylated nucleotides | Epigenetic regulation and gene expression silencing |

*Mnemonic to remember major SAM-derived products:*
**C**ats **E**at **P**referably **M**eat!
*   **C** = Creatine
*   **E** = Epinephrine
*   **P** = Phosphatidylcholine
*   **M** = Melatonin

#### Role in Polyamine Synthesis
Apart from donating its methyl group, SAM is also essential for the synthesis of [[polyamines]]. After undergoing decarboxylation, decarboxylated SAM donates its propylamine (carbon fragment) to synthesize [[spermidine]] and [[spermine]] (starting from Ornithine-derived putrescine).

#### The SAM Cycle (Fate and Regeneration)
After SAM donates its methyl group, it undergoes a series of reactions to be recycled back into Methionine:
1.  **Formation of SAH:** Following transmethylation, SAM is converted into S-Adenosylhomocysteine (SAH).
2.  **Hydrolysis:** SAH is rapidly hydrolyzed by Adenosylhomocysteinase (homocysteine hydrolase) into Homocysteine and [[Adenosine]].
3.  **Fates of Homocysteine:**
    *   **Remethylation (Resynthesis of Methionine):** Homocysteine is remethylated to Methionine by the enzyme Methionine synthase (Homocysteine methyltransferase). This reaction requires **[[Vitamin B12]] (Methylcobalamin)** and the methyl donor **N5-Methyltetrahydrofolate (N5-Methyl THF)**. 
    *   **Transsulfuration:** Alternatively, if methionine is abundant, homocysteine condenses with [[Serine]] to form Cystathionine via Cystathionine beta-synthase (requires [[Vitamin B6]]/PLP), ultimately leading to the synthesis of [[Cysteine]].

#### Clinical Correlations

*   **Primary Hypermethioninemia (MAT Deficiency):**
    *   **Biochemical Defect:** An inborn error of metabolism caused by the deficiency of the hepatic isoenzymes Methionine adenosyltransferase (MAT I and III).
    *   **Presentation:** Often benign and asymptomatic. However, severe loss of activity can result in growth retardation, neurological deficits, and a characteristic **foul halitosis / body odor resembling "boiled cabbage"** due to the buildup of dimethylsulfide.
*   **Folate Trap (THFA Starvation):** 
    *   A deficiency in Vitamin B12 blocks the Methionine synthase reaction.
    *   N5-Methyltetrahydrofolate cannot be converted back to free Tetrahydrofolate (THFA) and becomes "trapped".
    *   This leads to decreased SAM production, impairing critical transmethylation reactions and epigenetic modifications, alongside causing Homocysteinemia and [[Megaloblastic anemia]].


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
