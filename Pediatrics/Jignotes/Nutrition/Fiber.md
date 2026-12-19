---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 68
---

# Fiber

### Definition and Overview
Dietary fiber, also referred to as **non-digestible carbohydrates** or **unavailable carbohydrates**, consists of carbohydrate polymers that are not digested by the endogenous enzymes in the human [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. Although it lacks the high nutritive and energy-yielding values of simple carbohydrates, it plays a critical role in maintaining optimal gastrointestinal health and metabolic balance.

### Energy Content
*   While largely indigestible, **soluble fiber** undergoes fermentation by bacteria in the colon, yielding **2 kcal/g** of energy. 

### Classification and Examples
Dietary fibers are broadly classified based on their solubility in water, which dictates their physiological effects:
*   **Polysaccharides** and related polymers comprising fiber include:
    *   [[Cellulose]]
    *   Hemicellulose
    *   Pectin
    *   Gums
    *   Mucilage
    *   Lignin (a non-carbohydrate structural polymer).

> [!warning] Diagram Alert
> Classification flowchart of dietary fibers dividing them into soluble (pectins, gums, mucilages) and insoluble (cellulose, hemicellulose, lignin) components with their respective food sources.

### Physiological Functions
Dietary fiber is essential for several key physiological processes:
*   **Waste Elimination:** It provides roughage and bulk to the diet, which is crucial for the timely and effective elimination of waste. 
*   **Bowel Motility:** By increasing fecal mass, fiber stimulates [[peristalsis]], ensuring normal gut transit times.
*   **Microbiome Support:** Fiber undergoes fermentation to promote the growth and maintenance of normal intestinal microflora (acting as a prebiotic).
*   **Metabolic Regulation:** It possesses **bile acid-binding capacity**, which assists in the excretion of bile acids and consequently helps regulate blood cholesterol levels.

### Daily Requirements 
*   Fiber intake recommendations are generally based on total energy intake.
*   **Safe Recommended Level:** **40 g per 2000 kcal**.

### Dietary Sources
A balanced diet must incorporate various food groups to meet daily fiber requirements.
*   **Highly Rich Sources (>10 g per 100 g edible portion):** Wheat, jowar, bajra, ragi, maize, legumes, dhals, and fenugreek seeds.
*   **Good Sources:** Green leafy vegetables (excellent for soluble fiber), seasonal vegetables, fruits, cereals, and millets.

### Clinical Significance

#### 1. Management of Constipation
*   A diet deficient in fiber is a major contributing factor to idiopathic childhood constipation.
*   **Treatment:** The primary non-pharmacological management involves dietary modification to increase fiber and fluid intake. 
*   If dietary modifications fail, **bulk-forming laxatives** are utilized. These work on the same principle as dietary fiber—they increase fecal mass to stimulate peristalsis.

#### 2. Diabetes Mellitus
*   High-fiber diets are highly recommended in the nutritional management of [[Diabetes mellitus]] (both Type 1 and Type 2).
*   A daily intake of **more than 10 g/day** (primarily via increased consumption of fruits and vegetables) helps lower the overall [[glycemic index]] of meals and stabilizes post-prandial blood glucose levels.

#### 3. Precaution in Acute Diarrhea
*   While fiber is vital for healthy digestion, **high-fiber diets should be avoided** during episodes of acute diarrhea or [[cholera]] when the patient is being managed with an [[Acute Diarrhoeal Diseases|Oral Rehydration Solution]] (ORS). High fiber can increase osmotic load and purge rates.

### Mnemonic for Functions of Fiber
Remember the word **FIBER**:
*   **F**lora (Promotes growth of normal intestinal microflora)
*   **I**ncreases fecal bulk (Aids in waste elimination)
*   **B**ile acid-binding capacity
*   **E**nergy (Provides 2 kcal/g via colonic fermentation of soluble fiber)
*   **R**educes risk of [[constipation]]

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
