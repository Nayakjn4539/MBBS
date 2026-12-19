---
status: pending
tags: []
subject: Biochemistry
topic: Amino Acids And Proteins
up: 58
---
# General reactions of amino acids groups)

### General Reactions of [[Amino Acids]]

#### 1. Reactions Due to the Carboxyl Group (-COOH)

*   **Decarboxylation**
    The alpha-carboxyl group undergoes decarboxylation to release carbon dioxide ($CO_2$) and form highly active biogenic amines.
    *   **Enzyme**: Decarboxylase
    *   **Coenzyme**: Pyridoxal phosphate (PLP), the active form of [[Vitamin B6]].
    *   **Clinical Significance**: Forms potent biological effectors and neurotransmitters.
    
    *Mnemonic for major Biogenic Amines: **H**istamine is for **H**ives (from Histidine), **GABA** **G**uards the brain (from Glutamic acid), **T**yramine elevates **T**ension (from Tyrosine).*

| Amino Acid | Corresponding Biogenic Amine | Physiological Function / Significance |
| :--- | :--- | :--- |
| [[Histidine]] | [[Histamine]] | Mediator of allergic reactions and gastric acid secretion |
| [[Tyrosine]] | Tyramine / [[Dopamine Precursor - Levodopa\|Dopamine]] | Precursor for [[catecholamines]] (elevates blood pressure) |
| [[Tryptophan]] | Tryptamine / [[Serotonin]] | Neurotransmitter regulating sleep-wake cycle and mood |
| [[Glutamic acid]] | Gamma-amino butyric acid (GABA) | Major inhibitory neurotransmitter in the brain |
| [[Lysine]] | Cadaverine | Product of bacterial putrefaction in the gut |
| [[Cysteine]] | Beta-mercaptoethanolamine | Component of Coenzyme A |

*   **Amide Formation**
    The additional -COOH group of dicarboxylic amino acids can combine with [[ammonia]] to form corresponding amides.
    *   **Aspartic acid** + $NH_3$ $\rightarrow$ [[Asparagine]]
    *   **Glutamic acid** + $NH_3$ $\rightarrow$ [[Glutamine]]
    *   **Significance**: Glutamine serves as a non-toxic transport form of ammonia in the bloodstream, safely carrying it to the liver for the [[Urea Cycle]].

*   **Salt and Ester Formation**
    *   **Salts**: The -COOH group acts as an acid and forms salts with bases (e.g., sodium salt of an amino acid).
    *   **Esters**: The -COOH group reacts with alcohols to form amino acid esters.

#### 2. Reactions Due to the Amino Group (-NH2)

*   **[[Transamination]]**
    The reversible exchange of an alpha-amino group between an amino acid and an alpha-keto acid, forming a *new* amino acid and a *new* keto acid.
    *   **Enzymes**: Transaminases or Aminotransferases (e.g., [[Alanine transaminase|Alanine aminotransferase]] (ALT), [[Aspartate transaminase|Aspartate aminotransferase]] (AST)).
    *   **Coenzyme**: Pyridoxal phosphate (PLP).
    *   **Significance**: Crucial for the redistribution of amino groups, degradation of amino acids, and the biosynthesis of non-essential amino acids.

*   **Oxidative Deamination**
    The removal of the alpha-amino group as free ammonia ($NH_3$) with simultaneous oxidation to form an alpha-keto acid.
    *   **Major Example**: Glutamate $\rightleftharpoons$ Alpha-ketoglutarate + $NH_3$
    *   **Enzyme**: Glutamate dehydrogenase (utilizes $NAD^+$ or $NADP^+$).
    *   **Significance**: A key catabolic step that releases toxic ammonia to be detoxified into urea via the Urea Cycle.

*   **Ninhydrin Reaction**
    Alpha-amino acids react with ninhydrin reagent upon heating to form a purple-colored complex known as Ruhemann's purple.
    *   **Exception**: [[Proline]] and hydroxyproline (which contain a secondary amino group, making them imino acids) yield a yellow color.
    *   **Significance**: Extensively used in biochemical laboratories for the qualitative and quantitative estimation of amino acids (e.g., in paper chromatography).

#### 3. Reactions Due to the Sulfhydryl Group (-SH)

*   **Disulfide Bond Formation**
    Cysteine contains a highly reactive sulfhydryl group (also called a thiol group). Two cysteine molecules can undergo oxidation to form a strong covalent disulfide bond (-S-S-), creating a dimer known as Cystine.
    *   **Location**: Can occur intrachain (within the same polypeptide) or interchain (bridging different polypeptide chains).
    *   **Significance**: Critically maintains and stabilizes the active tertiary and quaternary structures of proteins. 
    *   **Clinical Example**: [[Insulin]] relies on one intrachain and two interchain disulfide bridges; [[Immunoglobulins]] use disulfide bonds to link heavy and light chains.

#### 4. Reactions Due to Both Carboxyl and Amino Groups

*   **[[Peptide Bond Formation]]**
    The alpha-carboxyl group of one amino acid condenses with the alpha-amino group of a second amino acid. A water molecule is eliminated (dehydration synthesis), forming a peptide bond (-CO-NH-).
    *   **Significance**: This is the fundamental linkage in biochemistry that allows amino acids to polymerize into polypeptides and functional [[Protein|proteins]].

    > [!warning] Diagram Alert
> Illustration showing the formation of a peptide bond between two generic amino acids, highlighting the elimination of a water molecule and the resulting -CO-NH- linkage

*   **Chelation with Heavy Metals**
    Both the $-NH_2$ and $-COOH$ groups can donate lone pairs of electrons to form co-ordination complexes (chelates) with heavy metal ions (e.g., $Cu^{2+}$, $Co^{2+}$, $Mn^{2+}$, $Ca^{2+}$).
    *   **Clinical Application**: [[D-Penicillamine]] (an amino acid derivative) is used therapeutically in [[Wilson's disease]] to chelate and excrete excess copper from the body.

#### 5. Reactions of Other Specific Side Chains (R-groups)

*   **Transmethylation**: The sulfur-containing amino acid [[Methionine]] is activated to [[S-adenosylmethionine]] (SAM), acting as the universal methyl ($CH_3$) donor in biological pathways.
*   **Glycosylation**: The amide groups of Glutamine and Asparagine form N-glycosidic bonds, while the hydroxyl groups of [[Serine]] and [[Threonine]] form O-glycosidic bonds with carbohydrates to create [[glycoproteins]].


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
