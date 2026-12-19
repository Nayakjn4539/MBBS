---
status: pending
tags: []
subject: Biochemistry
topic: Energy Metabolism And Nutrition
up: 699
---

# Glycemic Index

### Definition and Calculation of Glycemic Index

The **Glycemic Index (GI)** is a physiological measurement used to assess the effect of dietary **[[Carbohydrates]]** on **Blood Glucose** levels. It quantifies how rapidly a specific carbohydrate-containing food digests and raises blood sugar compared to a reference meal. 

The value is determined empirically through the **[[Glucose Tolerance Tests|Glucose Tolerance Test]]**, measuring the **Glycemic Response** (the rise and fall of blood glucose) over a 2-hour period. The reference meal is typically 50 g of pure **[[Glucose]]** (or an equivalent amount of white bread), which is arbitrarily assigned a GI score of 100.

**Formula for Calculation:**
The GI is calculated using the **Area Under the Curve** (AUC) of the blood glucose response:

$\text{Glycemic Index} = \frac{\text{Incremental AUC after 50 g of test food}}{\text{Incremental AUC after 50 g of reference food (glucose)}} \times 100$

> [!warning] Diagram Alert
> line graph comparing the 2-hour blood glucose response curve after eating a high glycemic index food versus a low glycemic index food, with the incremental area under the curve highlighted for both

### Classification of Foods Based on Glycemic Index

Foods are categorized into three distinct tiers based on their GI values.

| GI Classification | Value Range | Characteristics & Examples |
| :--- | :--- | :--- |
| **Low GI** | $\le$ 55 | **Characteristics:** Break down slowly, releasing glucose gradually into the bloodstream.<br>**Examples:** Most fruits (apples, cherries), nonstarchy vegetables, legumes, beans, peanuts, brown rice, milk, and unexpectedly, ice cream (due to its high fat content). |
| **Medium GI** | 56 – 69 | **Characteristics:** Moderate digestion and absorption rates.<br>**Examples:** Whole wheat products, basmati rice, sweet potatoes, bananas, table sugar (**[[Sucrose]]**). |
| **High GI** | $\ge$ 70 | **Characteristics:** Digest rapidly, causing steep spikes in blood glucose and a subsequent steep fall.<br>**Examples:** White rice (polished), white bread, baked potatoes, potato chips, cornflakes, watermelon. |

### Factors Influencing the Glycemic Index

The complexity of the carbohydrate and the presence of other macronutrients drastically alter the digestion and absorption rates. 

*   **Complexity of Carbohydrate:** Simple **[[Monosaccharides]]** (like glucose) and highly refined starches have a very high GI. Complex starches take longer to be broken down by digestive enzymes, lowering the GI.
*   **Presence of [[Carbohydrates and Dietary Fiber|Dietary Fiber]]:** Soluble fiber forms a viscous gel in the gastrointestinal tract, delaying gastric emptying and impeding the rapid absorption of glucose, significantly blunting the **Glycemic Response**.
*   **Co-ingestion of Dietary Fat and [[Protein]]:** Combining carbohydrates with fats and proteins slows down digestion. For example, despite containing sugar, ice cream has a low GI (35-40) strictly because its high fat content slows gastric emptying and glucose absorption.

> **Mnemonic for factors that lower GI:** 
> **F**oods **F**all **P**rogressively
> **F**at, **F**iber, **P**rotein — adding these to a meal slows digestion and causes the blood sugar to *fall progressively* rather than spike!

### Glycemic Index vs. Glycemic Load

While the GI tells us *how rapidly* a carbohydrate turns into blood glucose, it does not account for the *quantity* of carbohydrate actually consumed in a typical serving. To address this, the concept of **Glycemic Load (GL)** is used.

**Definition of GL:**
The GL evaluates the overall impact of a standard serving size of a food on blood sugar levels. 

$\text{Glycemic Load} = \frac{\text{Glycemic Index} \times \text{Grams of Carbohydrate in Serving}}{100}$

*   **Classic Clinical Example:** Carrots have a notably *high GI*, meaning the carbohydrates they do contain are absorbed quickly. However, a standard serving of carrots contains very few total carbohydrates, resulting in a *very low GL*.

### Clinical Significance and Health Benefits

Implementing a diet rich in low-GI and low-GL foods presents profound therapeutic benefits, particularly in the management of metabolic disorders such as **[[Diabetes Mellitus]]** and **[[Metabolic Syndrome]]**.

1.  **Improved Glycemic Control:** Low-GI foods prevent sharp spikes in postprandial **Blood Glucose**, reducing the sudden demand for **[[Insulin]]** secretion from the **[[Pancreas]]**. This is essential in the long-term management of diabetic patients.
2.  **Promotion of Satiety & Weight Management:** Foods with a low GI delay gastric emptying, creating a prolonged sense of satiety (fullness). This helps to naturally limit caloric intake, combatting **[[Obesity]]**.
3.  **Lipid Profile Optimization:** Low-GI diets are associated with improved **[[Plasma Lipids]]**, including reductions in total cholesterol and **[[Triacylglycerols]]**, thus lowering the risk for **[[Ischemic Heart Disease]]**.
4.  **Sustained Energy:** Because glucose is released gradually, there is a steady supply of energy avoiding the characteristic "crash" or reactive hypoglycemia that follows high-GI meals.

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
