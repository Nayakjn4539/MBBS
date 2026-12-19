---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 234
---

# Coenzymes and Cofactors of Citric Acid Cycle

### Vitamin-Derived Coenzymes in the Citric Acid Cycle

The continuous operation of the Citric Acid Cycle (also known as the [[Citric Acid Cycle\|Krebs cycle]] or TCA cycle) is strictly dependent on the availability of several coenzymes that are derived from [[Vitamins (Water Soluble - B Complex, C)|B-complex vitamins]]. These molecules primarily act as electron acceptors or carriers of specific chemical groups.

*   **[[Vitamin B3|Niacin]] (Vitamin B3):** Serves as the precursor for Nicotinamide Adenine Dinucleotide (NAD+). It acts as the primary electron acceptor for three key dehydrogenation steps catalyzed by [[isocitrate dehydrogenase]], [[alpha-ketoglutarate dehydrogenase]], and malate dehydrogenase.
*   **[[Vitamin B2|Riboflavin]] (Vitamin B2):** Serves as the precursor for Flavin Adenine Dinucleotide (FAD). It is the specific electron acceptor for succinate dehydrogenase.
*   **[[Vitamin B1|Thiamine]] (Vitamin B1):** Converted into its active form, thiamine pyrophosphate (TPP). It functions as a required coenzyme for the oxidative decarboxylation step catalyzed by the alpha-ketoglutarate dehydrogenase complex.
*   **[[Pantothenic acid]] (Vitamin B5):** A structural component of Coenzyme A (CoA). It attaches to active carboxylic acid residues to form energy-rich thioester bonds, directly participating in the cycle as [[Acetyl-CoA carboxylase|acetyl-CoA]] and succinyl-CoA.
*   **Lipoic acid:** Serves as an essential coenzyme for the alpha-ketoglutarate dehydrogenase reaction, helping transfer the acyl group to Coenzyme A. 

### Essential Metal Cofactors

In addition to vitamin-derived coenzymes, several metalloproteins and metal-activated enzymes within the Citric Acid Cycle require inorganic minerals to function:

*   **[[Magnesium]] (Mg2+) and [[Manganese]] (Mn2+):** Required for the catalytic activity of isocitrate dehydrogenase. These cations help stabilize the intermediate during the decarboxylation of oxalosuccinate to alpha-ketoglutarate. 
*   **[[Iron]] (Fe2+ / Fe3+):** Functions within Iron-Sulfur clusters (Fe-S clusters). It is an integral component of aconitase (which isomerizes [[citrate]] to isocitrate) and succinate dehydrogenase (which physically links the TCA cycle directly to the [[Electron Transport Chain]]).

> [!warning] Diagram Alert
> Flowchart illustrating the Citric Acid Cycle enzymes with their specific vitamin-derived coenzymes and metal cofactors acting at each respective step

### The [[Alpha-ketoglutarate Dehydrogenase#Alpha-ketoglutarate Dehydrogenase Complex|Alpha-Ketoglutarate Dehydrogenase Complex]]

The alpha-ketoglutarate dehydrogenase enzyme is structurally and functionally homologous to the [[pyruvate dehydrogenase complex]]. It is a massive [[multienzyme complex]] that requires the concerted action of **five different coenzymes** to successfully catalyze the conversion of alpha-ketoglutarate to succinyl-CoA. 

**Mnemonic to remember the 5 coenzymes:**
*â€œ**T**ender **L**oving **C**are **F**or **N**ancyâ€*
*   **T** = **Thiamine Pyrophosphate (TPP)**
*   **L** = **Lipoamide / Lipoic Acid**
*   **C** = **Coenzyme A (CoA)**
*   **F** = **FAD**
*   **N** = **NAD+**

> [!warning] Diagram Alert
> Structure of the alpha-ketoglutarate dehydrogenase multienzyme complex demonstrating the sequential action and physical placement of its 5 coenzymes

### Summary of TCA Cycle Enzymes and their Corresponding Cofactors

| Enzyme | Reaction Catalyzed | Coenzymes & Cofactors Required | Source Vitamin |
| :--- | :--- | :--- | :--- |
| **Aconitase** | Citrate $\rightarrow$ Isocitrate | Iron-sulfur cluster (Fe2+) | None |
| **Isocitrate dehydrogenase** | Isocitrate $\rightarrow$ Alpha-ketoglutarate + CO2 | NAD+, Magnesium (Mg2+) or Manganese (Mn2+) | Niacin |
| **Alpha-ketoglutarate dehydrogenase** | Alpha-ketoglutarate $\rightarrow$ Succinyl-CoA + CO2 | Thiamine Pyrophosphate, Lipoic acid, Coenzyme A, FAD, NAD+ | Thiamine, Pantothenic acid, Riboflavin, Niacin |
| **Succinate dehydrogenase** | Succinate $\rightarrow$ Fumarate | FAD, Iron-sulfur cluster | Riboflavin |
| **Malate dehydrogenase** | Malate $\rightarrow$ [[Oxaloacetate]] | NAD+ | Niacin |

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
