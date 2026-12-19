---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 370
---
# Adipokines

### Definition and Overview
Adipokines (also known as adipocytokines) are cell-signaling proteins secreted by [[white adipose tissue]] (WAT). Originally considered a simple energy storage depot, adipose tissue is now recognized as a highly active endocrine organ. These hormones play a critical role in [[Adipocyte Differentiation|energy homeostasis]], appetite regulation, lipid and carbohydrate metabolism, and the modulation of insulin sensitivity and [[inflammation]].

> [!warning] Diagram Alert
> Flowchart showing the secretion of various adipokines from white adipose tissue and their target organs including the brain (hypothalamus), liver, and skeletal muscle

### Major Adipokines

#### 1. Adiponectin (The "Good" Adipokine)
*   **Structure:** A 224-amino acid peptide hormone produced exclusively by adipocytes.
*   **Mechanism of Action:** Exerts its effects primarily through the activation of AMP-activated protein kinase (AMPK). 
*   **Metabolic Effects:**
    *   **Skeletal Muscle:** Promotes the uptake and oxidation of [[fatty acids]].
    *   **Liver:** Blocks the synthesis of fatty acids (lipogenesis) and inhibits [[gluconeogenesis]].
    *   **Systemic:** Increases insulin sensitivity, improves glucose tolerance, and reduces circulating [[free fatty acids]] (FFA). It also acts as an anti-inflammatory agent.
*   **Clinical Correlation:** Plasma levels of adiponectin parallel [[High Density Lipoprotein|HDL cholesterol]] levels. Its concentration is **inversely correlated** with body fat percentage (levels fall in obesity, [[type 2 diabetes mellitus]], and [[metabolic syndrome]]). Drugs like [[thiazolidinediones]] increase adiponectin levels.

#### 2. [[Leptin]] (The Satiety Hormone)
*   **Structure:** A small peptide hormone produced primarily by adipocytes.
*   **Mechanism of Action:** Binds to specific leptin receptors in the Adrenal Gland of the brain.
*   **Metabolic Effects:** Suppresses appetite (promotes satiety) and increases [[Nonexercise Activity Thermogenesis|energy expenditure]]. 
*   **Clinical Correlation:** Plasma leptin levels increase proportionally with body fat mass. In obesity, individuals typically develop leptin resistance, meaning that despite high circulating levels, the appetite-suppressing effects are blunted.

#### 3. Resistin
*   **Origin:** Secreted primarily by [[macrophages]] residing within the fat depot, rather than the adipocytes themselves.
*   **Metabolic Effects:** A small pro-inflammatory molecule with potent hyperglycemic action. It increases hepatic glucose output and strongly induces insulin resistance.
*   **Clinical Correlation:** Elevated in obesity and insulin-resistant states.

#### 4. Tumor Necrosis Factor-alpha (TNF-α) and Interleukin-6 (IL-6)
*   **Origin:** Pro-inflammatory [[Cytokines|cytokines]] produced by adipose-resident macrophages and adipocytes.
*   **Metabolic Effects:** They impair insulin signaling pathways in the liver and skeletal muscle.
*   **Clinical Correlation:** Elevated levels in obesity contribute to chronic, low-grade systemic inflammation, driving the pathogenesis of insulin resistance, [[atherosclerosis]], and type 2 diabetes mellitus.

#### 5. Retinol-Binding Protein 4 (RBP4)
*   **Metabolic Effects:** Overexpression of RBP4 impairs insulin action in both the liver and skeletal muscle.
*   **Clinical Correlation:** High serum RBP4 levels are strongly associated with insulin resistance in obese humans and those with type 2 diabetes mellitus.

### Other Factors Influencing Adipose-Brain Axis
While not exclusively adipokines, these molecules interact closely with adipose tissue metabolism:
*   **[[Ghrelin]]:** The "hunger hormone" produced by the stomach. Levels increase before meals and decrease after. It plays a role in cognitive adaptation, activates the endothelial isoform of nitric oxide synthase, and stimulates [[growth hormone]] secretion.
*   **Galanin:** A neuropeptide that specifically increases the craving for fatty foods.
*   **Non-esterified fatty acids (NEFAs):** Released from adipose tissue during fasting. High circulating NEFAs reduce adipocyte and muscle glucose uptake but promote hepatic glucose output, thereby inducing insulin resistance (a phenomenon known as the glucose-fatty acid cycle or Randle cycle).

### Comparison of Key Adipokines

| Feature | Adiponectin | Leptin | Resistin / TNF-α / IL-6 |
| :--- | :--- | :--- | :--- |
| **Primary Source** | Adipocytes | Adipocytes | Adipose macrophages & adipocytes |
| **Effect on Insulin** | Increases sensitivity | Modulates sensitivity | Induces resistance |
| **Effect on Inflammation** | Anti-inflammatory | Pro-inflammatory | Strongly Pro-inflammatory |
| **Levels in Obesity** | **Decreased** | **Increased** (Resistance occurs) | **Increased** |
| **Key Target Organs** | Liver, Skeletal Muscle | Hypothalamus (Brain) | Liver, Skeletal Muscle |

### Easy to Remember Mnemonic
To remember the major adipokines and their roles, use the mnemonic **A L T E R**:
*   **A** - **Adiponectin** (Anti-inflammatory, increases insulin sensitivity; decreases in obesity)
*   **L** - **Leptin** (Lowers appetite; increases in obesity due to resistance)
*   **T** - **Tumor Necrosis Factor-alpha** (TNF-α) (Pro-inflammatory, causes insulin resistance)
*   **E** - **Energy homeostasis** disruptors (IL-6, NEFAs)
*   **R** - **Resistin** / **Retinol-Binding Protein 4** (RBP4) (Raises blood sugar, induces insulin resistance)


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
