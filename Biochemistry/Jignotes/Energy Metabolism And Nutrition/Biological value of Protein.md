---
status: pending
tags: []
subject: Biochemistry
topic: Energy Metabolism And Nutrition
up: 694
---

# Biological value of Protein

### Biological Value (BV) of Protein

**Definition and Core Concept**
The Biological Value (BV) is a fundamental metric in [[Blood Glucose Regulation|energy metabolism]] and nutrition that evaluates the nutritional quality of a dietary protein. It is defined as the ratio between the amount of nitrogen retained in the body and the nitrogen absorbed from the diet during a specific interval. Essentially, it measures the efficiency with which the body utilizes absorbed [[amino acids]] to synthesize new tissue proteins for growth and repair. 

**Calculation of Biological Value**
The Biological Value is mathematically derived by measuring the [[nitrogen balance]] of an individual, accounting for both dietary intake and biological losses. 

*   **Standard Formula:** 
    **BV = (Retained Nitrogen / Absorbed Nitrogen) × 100**

To isolate the nitrogen exclusively used from the dietary source, endogenous (obligatory) nitrogen losses must be factored into the exact calculation:
*   **Retained Nitrogen** = Food N₂ – (Faecal N₂ – Metabolic Faecal N₂) – (Urinary N₂ – Endogenous Urinary N₂).
*   **Absorbed Nitrogen** = Food N₂ – (Faecal N₂ – Metabolic Faecal N₂).

> [!warning] Diagram Alert
> flowchart showing the intake, absorption, and retention of nitrogen from dietary protein to calculate biological value

**Factors Influencing Biological Value**
Several specific variables dictate the Biological Value of a given protein source:
1.  *Amino Acid Composition:* The presence, total amounts, and relative proportions of [[proteins#Essential Amino Acids|essential amino acids]] limit the efficiency of overall protein synthesis. If a protein lacks even one [[Amino Acid|essential amino acid]], its biological value drops significantly.
2.  *Nutritional Availability:* The rate of liberation and absorption of the constituent amino acids during the process of digestion within the gastrointestinal tract.
3.  *Food Processing and Preparation:* Cooking and commercial processing methods can beneficially or adversely alter the availability of amino acids, thereby modifying the protein quality.

**Biological Value of Common Food Proteins**
Animal proteins generally possess a higher Biological Value than vegetable proteins because they contain optimal ratios of all essential amino acids. Egg protein is considered the gold standard reference protein against which other proteins are compared.

| Protein Source | Biological Value (BV) |
| :--- | :--- |
| Whole Egg | 94 |
| Rice | 86 |
| Cow's Milk | 85 |
| Fish | 70–80 |
| Liver | 77 |
| Pork | 77 |
| Beef | 69 |
| Wheat | 67 |
| Soya Bean | 64 |
| Ground Nut | 54 |

*(Data derived from standard nutritional assessment evaluations)*

*Mnemonic to remember top animal protein sources by BV (High to Low):*
**E**very **M**orning **F**ish **L**eaves **P**rotein **B**ehind
(**E**gg, **M**ilk, **F**ish, **L**iver, **P**ork, **B**eef)

**Other Indices of Protein Quality**
While Biological Value strictly measures retained versus absorbed nitrogen, other parameters are used concurrently to evaluate holistic nutritional quality:
*   **[[Classification of Foods and Nutrients\|Net Protein Utilization]] (NPU):** Represents the percentage of ingested nitrogen that is retained in the body, intrinsically accounting for the digestibility of the protein.
*   **Protein Efficiency Ratio (PER):** Measures the weight gain of a growing animal divided by its total protein intake over a standard period.
*   **Chemical Score:** Compares the amino acid composition of a test protein to a reference protein (usually egg protein) to identify the most limiting essential amino acid.

**Concept of Mutual Supplementation**
Because plant sources often lack one or more essential amino acids (e.g., wheat is limiting in [[lysine]]), mixing different vegetable proteins—like combining cereals and pulses—can provide a complete amino acid profile. This dietary strategy effectively increases the combined Biological Value of the meal, mimicking the quality of animal proteins.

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
