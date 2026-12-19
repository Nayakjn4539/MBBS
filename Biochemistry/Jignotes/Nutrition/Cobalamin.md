---
status: pending
tags: []
subject: Biochemistry
topic: Nutrition
up: 676
---

# Cobalamin

### Chemistry and Structure of Cobalamin

[[Vitamin B12|Cobalamin]] (also known as Vitamin B12 or the antipernicious anemia factor) is a complex, water-soluble vitamin. 

*   **Structure:** It contains a central cobalt ion coordinated by a corrin ring (a tetrapyrrole structure similar to the porphyrin ring of heme).
*   **Vitamers:** The sixth coordination position of the cobalt ion can be occupied by different chemical groups, creating various active and inactive forms of the vitamin:
    *   *Cyanocobalamin*: The synthetic, commercially available form used in supplements.
    *   *Hydroxycobalamin*: A natural form often used in therapeutic injections.
    *   *Methylcobalamin*: One of the major active coenzyme forms in the human body.
    *   *Deoxyadenosylcobalamin* (or Adenosylcobalamin): The other major active coenzyme form.

### Dietary Sources and Daily Requirements

Unlike most other vitamins, Vitamin B12 is exclusively synthesized by microorganisms (bacteria). It is entirely absent in plant foods.

| Feature | Details |
| :--- | :--- |
| **Dietary Sources** | Animal products such as meat, liver, poultry, fish, eggs, and dairy products. Fermented foods like yogurt, soya sauce, and sauerkraut also contain the vitamin due to bacterial synthesis. |
| **Daily Requirement (RDA)** | Adults: 1-2 Âµg/day. <br> Pregnancy and Lactation: 2-4 Âµg/day. |

### Absorption, Transport, and Storage

The absorption of Cobalamin is complex and requires a healthy gastrointestinal tract. A failure at any point in this pathway leads to severe deficiency. 

> [!warning] Diagram Alert
> flowchart showing the absorption pathway of Vitamin B12 from stomach to the ileum including R-protein and Intrinsic Factor

1.  **Stomach:** Dietary Vitamin B12 is bound to proteins. Acid hydrolysis and [[pepsin]] in the stomach release the free vitamin, which immediately binds to a protective salivary glycoprotein called R-protein (also known as haptocorrin). 
2.  **Duodenum:** Pancreatic enzymes (trypsin) degrade the R-protein, releasing the Vitamin B12. 
3.  **Binding to Intrinsic Factor:** The free vitamin binds to Intrinsic Factor (IF), a crucial glycoprotein secreted by the gastric parietal cells of the stomach. 
4.  **Ileum Absorption:** The Cobalamin-Intrinsic Factor complex travels to the terminal ileum, where it binds to a specific receptor called cubilin and is absorbed into the enterocytes.
5.  **Blood Transport:** Once in the circulation, it is transported to tissues bound to a carrier protein called Transcobalamin II.
6.  **Storage:** Uniquely among water-soluble vitamins, Vitamin B12 is stored in large amounts in the body. The liver stores 2 to 5 mg of the vitamin, an amount sufficient to meet physiological needs for 3 to 6 years. 

> **Mnemonic for B12 Absorption Journey:**
> *â€œ**S**ome **P**eople **I**ngest **I**mportant **T**hingsâ€*
> **S**aliva (R-binder) âž” **P**arietal cells (Intrinsic Factor) âž” **I**ntestine (Proteases release B12) âž” **I**leum (Absorption) âž” **T**ranscobalamin (Blood transport).

### Biochemical Functions (Coenzyme Roles)

In humans, Cobalamin acts as a coenzyme for only two essential enzymatic reactions:

#### 1. Isomerization of Methylmalonyl-CoA to Succinyl-CoA
*   **Enzyme:** Methylmalonyl-CoA mutase.
*   **Coenzyme Form:** Deoxyadenosylcobalamin.
*   **Significance:** Converts [[One-Carbon Metabolism\|methylmalonyl-CoA]] (derived from the breakdown of odd-chain fatty acids and branched-chain amino acids like valine and isoleucine) into succinyl-CoA, an intermediate of the [[Citric Acid Cycle|Krebs cycle]]. 

#### 2. Remethylation of Homocysteine to Methionine
*   **Enzyme:** Methionine synthase (also known as homocysteine methyltransferase).
*   **Coenzyme Form:** Methylcobalamin.
*   **Significance:** Facilitates the transfer of a methyl group from N5-methyltetrahydrofolate to [[One-Carbon Metabolism|homocysteine]], synthesizing the essential amino acid [[methionine]] and releasing free tetrahydrofolate (THF).

### The Folate Trap Hypothesis

The metabolism of Vitamin B12 and [[Folic Acid|Folic acid]] are deeply intertwined. The reaction converting homocysteine to methionine is the *only* pathway in the body that can remove the methyl group from N5-methyltetrahydrofolate to regenerate free tetrahydrofolate (THF). 
*   In a state of [[Vitamin B12 deficiency]], this reaction is blocked. 
*   As a result, intracellular folate becomes "trapped" as the useless N5-methyltetrahydrofolate. 
*   This folate trap leads to a functional folate deficiency, impairing purine and pyrimidine synthesis, thereby halting DNA synthesis in rapidly dividing cells (like those in the bone marrow) and causing [[megaloblastic anemia]].

### Deficiency Manifestations

Because of extensive hepatic stores, clinical symptoms of deficiency take years to manifest. When they do, the effects are profound and involve the hematological and nervous systems:

*   **[[Pernicious Anemia]]:** The most common cause of B12 deficiency. It is an autoimmune disease characterized by the destruction of gastric parietal cells, leading to a lack of Intrinsic Factor. Without Intrinsic Factor, Vitamin B12 cannot be absorbed.
*   **Megaloblastic Anemia:** Impaired DNA synthesis leads to the release of large, immature red blood cells (megaloblasts) into the circulation.
*   **Neurological Disorders ([[Vitamin B12 Deficiency#Subacute Combined Degeneration of the Spinal Cord|Subacute combined degeneration of the spinal cord]]):** Deficiency blocks the methylmalonyl-CoA mutase reaction, causing the accumulation of methylmalonyl-CoA. This accumulated metabolite acts as a competitive inhibitor of malonyl-CoA in [[Lipogenesis|fatty acid synthesis]], leading to the incorporation of abnormal, branched-chain fatty acids into the myelin sheath. This results in progressive demyelination, causing numbness, paresthesias, abnormal reflexes, dementia, and potentially irreversible CNS damage.
*   **Methylmalonic Aciduria:** Excess methylmalonyl-CoA is converted to methylmalonic acid and excreted in the urine.
*   **Hyperhomocysteinemia:** Elevated blood homocysteine levels due to failed remethylation. This is an independent risk factor for coronary artery disease, thrombosis, and stroke. 

### Clinical Assessment and Diagnosis

*   **Serum Markers:** Elevated levels of serum methylmalonic acid and homocysteine are sensitive functional indicators of Vitamin B12 deficiency. 
*   **[[Schilling Test]]:** Used historically to differentiate the causes of B12 malabsorption (e.g., distinguishing pernicious anemia from general intestinal malabsorption) by administering radiolabeled Cobalamin.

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
