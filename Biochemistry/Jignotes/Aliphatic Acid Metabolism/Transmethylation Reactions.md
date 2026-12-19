---
status: pending
tags: []
subject: Biochemistry
topic: Aliphatic Acid Metabolism
up: 490
---
### TRANSMETHYLATION REACTIONS

**Definition**
Transmethylation is the biochemical process wherein a biologically labile methyl group (-CH3) is transferred from an active methyl donor to a specific acceptor molecule. This reaction is highly exergonic and is essential for the functional activation of many physiological compounds.

#### The Principal Methyl Donor: S-Adenosylmethionine (SAM)
The universal methyl donor in the human body is **[[S-adenosylmethionine]] (SAM)**, also known as **Active methionine**.
*   **Formation:** [[Methionine]] reacts with [[Adenosine triphosphate]] (ATP) to form SAM. 
*   **Enzyme:** Methionine adenosyltransferase (MAT).
*   **Cofactors:** Magnesium ($Mg^{2+}$) and [[Glutathione]] (GSH).
*   **Energetics:** In this activation, ATP donates its entire adenosine moiety and loses three phosphate groups (one as orthophosphate and two as pyrophosphate). The methyl group forms a high-energy sulfonium bond ($-S \sim CH_3$), granting it high lability for transfer.

> [!warning] Diagram Alert
> The S-Adenosylmethionine (SAM) cycle, showing the synthesis of SAM from Methionine and ATP, methyl group donation yielding S-Adenosylhomocysteine, hydrolysis to Homocysteine, and remethylation back to Methionine via Vitamin B12 and Folate.

#### The S-Adenosylmethionine (SAM) Cycle
The continuous transfer of methyl groups operates via a cyclical pathway to conserve and regenerate Methionine:
1. **Transmethylation:** SAM donates its methyl group to a target acceptor via specific **Methyltransferases**. 
2. **Formation of SAH:** Following methyl donation, SAM is converted into **S-adenosylhomocysteine (SAH)**.
3. **Hydrolysis:** SAH is rapidly hydrolyzed by Adenosylhomocysteinase into [[Adenosine]] and **[[One-Carbon Metabolism|Homocysteine]]**.
4. **Remethylation (Regeneration):** Homocysteine accepts a methyl group to regenerate Methionine. 
    *   **Enzyme:** Homocysteine methyltransferase (Methionine synthase).
    *   **Coenzymes:** **[[Vitamin B12]]** (Methylcobalamin) and **N5-methyl tetrahydrofolate** (N5-Methyl THF). 

#### Key Transmethylation Reactions
Many physiologically critical molecules only become active after receiving a methyl group. The enzyme catalyzing these transfers is generally termed an O-methyltransferase or N-methyltransferase. 

| Methyl Acceptor | Methylated Product | Biological Function/Significance |
| :--- | :--- | :--- |
| **[[Norepinephrine]]** | **[[Epinephrine]]** (Adrenaline) | Major hormone of the [[Adrenal medulla]]; acts as a neurotransmitter/vasopressor. |
| **Guanidoacetate** | **Creatine** | Serves as an energy reservoir ([[Creatine phosphate]]) in skeletal muscle. |
| **Ethanolamine** | **Choline** | Component of [[Phospholipids]] and precursor for [[Acetylcholine]]. |
| **[[Phosphatidylethanolamine]]** (Cephalin) | **[[Phosphatidylcholine]]** (Lecithin) | Major structural membrane lipid and essential [[lung surfactant]]. |
| **N-Acetylserotonin** | **[[Melatonin]]** | Hormone of the [[Pineal gland]] regulating the [[Circadian rhythm]] and sleep-wake cycle. |
| **Nicotinamide** | **N-Methylnicotinamide** | Excretory form of [[Vitamin B3\|Niacin]] in urine. |
| **[[DNA]] (Cytosine residues)** | **Methylcytosine** | Causes Gene silencing / Gene repression (Key mechanism in Epigenetics). |
| **[[tRNA]] bases** | **Methylated tRNA bases** | Ensures structural stability and proper anticodon-codon recognition. |

> **Mnemonic for Important Products of Transmethylation:**
> **M E C C A**
> **M** - **Melatonin** (from N-Acetylserotonin)
> **E** - **Epinephrine** (from Norepinephrine)
> **C** - **Creatine** (from Guanidoacetate)
> **C** - **Choline** (from Ethanolamine)
> **A** - **Active DNA/RNA** (Epigenetic/Structural methylation)

#### Clinical & Biomedical Significance
*   **[[One-Carbon Metabolism\|Folate Trap]] (Methyl Trap Hypothesis):** A deficiency in Vitamin B12 prevents the conversion of Homocysteine back to Methionine. Consequently, [[Folic Acid|Folic acid]] remains trapped as N5-methyl tetrahydrofolate, making it unavailable for other essential one-carbon transfers (leading to [[Megaloblastic anemia]] and reduced transmethylation capacity).
*   **Homocystinuria:** Deficiencies in Methionine synthase, Vitamin B12, or Methylene tetrahydrofolate reductase (MTHFR) impair the remethylation of Homocysteine. High levels of Homocysteine accumulate, causing endothelial damage, promoting [[Atherosclerosis]], and increasing the risk of thrombosis.
*   **Prevention of [[Fatty Liver]]:** Transmethylation plays a crucial role in preventing lipid accumulation in the liver. Choline and Methionine act as **[[Lipotropic factors]]**. By promoting the synthesis of Phosphatidylcholine, they facilitate the packaging and export of Very Low-Density Lipoprotein (VLDL) from the liver, preventing hepatic steatosis.
*   **Epigenetic modifications:** Hypermethylation of CpG islands in the promoter regions of DNA is a fundamental mechanism of gene silencing and genomic imprinting, heavily implicated in the pathogenesis of various Cancers (e.g., silencing of [[Tumor suppressor genes]]).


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
