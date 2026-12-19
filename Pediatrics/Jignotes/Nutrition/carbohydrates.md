---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 65
---

### Carbohydrates

Carbohydrates are essential macronutrients and serve as the principal source of energy in the human diet, particularly in the Indian diet where they contribute to the bulk of daily caloric intake.

#### Functions of Carbohydrates
*   **Primary Energy Source**: They are the main fuel for the body, with [[glucose]] being the basic unit utilized by cells.
*   **Protein-Sparing Action**: Adequate carbohydrate intake prevents the breakdown of tissue proteins for energy.
*   **Prevention of [[Ketosis]]**: A lack of carbohydrates (less than 30% of the diet) forces the body to utilize fat for energy, which can lead to the excessive accumulation of ketone bodies, weight loss, and tissue breakdown.
*   **Dietary Properties**: They contribute significantly to the taste, texture, and bulk of the diet. 
*   **Digestion Aid**: They are essential for the proper digestion and assimilation of other foods.

#### Classification of Carbohydrates

Carbohydrates are broadly divided into simple and complex forms based on their chemical structure and speed of digestion.

| Category | Subtypes | Characteristics & Dietary Sources |
| :--- | :--- | :--- |
| **Simple Carbohydrates** | [[Monosaccharides]] | Basic sugar units; found in fruits, vegetables, and honey (e.g., Glucose, [[Fructose]]). |
| | [[Disaccharides]] | Formed by two monosaccharide units; examples include [[Sucrose]] (table sugar) and [[Lactose]] (found in milk). |
| **Complex Carbohydrates** | Oligosaccharides | Short chains of monosaccharides. |
| | Polysaccharides | Long chains of monosaccharides; primarily [[Starch]] found in cereals, millets, pulses, and root vegetables. |

> [!warning] Diagram Alert
> Flowchart classifying carbohydrates into simple (monosaccharides, disaccharides) and complex (oligosaccharides, polysaccharides) with specific dietary examples for each branch

#### Digestion, Metabolism, and Storage
*   **Energy Yield**: The metabolism of 1 gram of carbohydrate yields **4 kcal** of energy.
*   **Metabolic Fate**: The basic unit of absorbed carbohydrate is glucose, which circulates in the blood to be used as fuel.
*   **Storage**: Excess glucose is converted to [[glycogen]] and stored in the liver and skeletal muscle. 
*   **Fat Conversion**: Once glycogen storage capacities are reached, any further excess carbohydrates are converted to and stored as fat.

#### [[Carbohydrates and Dietary Fiber|Dietary Fiber]] (Non-digestible Carbohydrates)
Dietary fiber determines the overall quality of carbohydrate intake. They are complex carbohydrates (predominantly polysaccharides) that resist digestion by human gut enzymes. 

*   **Components**: Includes [[Cellulose]], Hemicellulose, Pectin, Gums, Mucilage, and Lignin.
    *   *Mnemonic to remember types of fiber*: **C**an **H**e **P**lease **G**et **M**ore **L**eaves? (Cellulose, Hemicellulose, Pectin, Gums, Mucilage, Lignin).
*   **Dietary Sources**: Primarily obtained from cereals, millets, green leafy vegetables, and fruits.
*   **Physiological Roles**:
    *   **Bowel Function**: Provides bulk to the diet and is crucial for the regular elimination of waste.
    *   **Microbiome Health**: Promotes the growth and maintenance of normal intestinal microflora.
    *   **Cholesterol/Bile Management**: Possesses active bile acid binding capacity, which aids in waste excretion and lipid management.
*   **Energy Yield**: While largely indigestible, *soluble fiber* undergoes bacterial fermentation in the colon, yielding short-chain fatty acids and providing approximately **2 kcal/g** of energy.

#### Recommended Dietary Allowances (RDA)
*   **Total Carbohydrates**: It is recommended that **55-60%** of total daily energy intake should be derived from carbohydrates.
*   **Minimum Threshold**: Intake should not fall below 30% of total calories to prevent the onset of ketosis.
*   **Dietary Fiber**: The recommended safe level of fiber intake is **40 g per 2000 kcal** of energy consumed.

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
