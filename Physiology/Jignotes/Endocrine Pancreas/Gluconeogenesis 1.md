---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 931
---

# Gluconeogenesis 1

### Definition and Key Substrates
[[Gluconeogenesis]] is the metabolic process of synthesizing [[glucose]] from non-carbohydrate precursors. This process occurs predominantly in the liver ([[Bilirubin Metabolism|hepatocytes]]) during the fasting phase to maintain normal plasma glucose levels and ensure an uninterrupted energy supply to glucose-dependent tissues like the [[central nervous system]].

The primary substrates utilized in gluconeogenesis include:
*   **[[Amino acids]]:** Especially glucogenic amino acids (e.g., alanine) derived from the breakdown of skeletal muscle proteins.
*   **Lactate:** Produced by anaerobic [[glycolysis]] in [[Red Cells|erythrocytes]] and exercising skeletal muscle.
*   **[[Glycerol]]:** Derived from the [[lipolysis]] of [[triglycerides]] in adipose tissue.

> [!warning] Diagram Alert
> Schematic diagram showing the influx of amino acids, lactate, and glycerol into a hepatocyte and the enzymatic steps converting them into glucose for release into the bloodstream

### Hormonal Regulation by the Endocrine Pancreas
The endocrine pancreas is the primary regulator of [[Fasting Metabolic Phase#Hepatic Glucose Production|hepatic glucose production]]. It orchestrates the balance between anabolic and catabolic states via the reciprocal secretion of [[insulin]] and [[glucagon]].

#### 1. Inhibition by Insulin (The Fed/Digestive State)
Insulin is the body's major antidiabetogenic hormone, secreted by the [[beta cells]] of the [[Islets of Langerhans]] in response to high [[Blood glucose homeostasis|blood glucose]]. It potently **inhibits** gluconeogenesis.
*   **Intracellular Signaling Mechanism:** Insulin binds to the insulin receptor (a [[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]] on the [[cell membrane]]), triggering the recruitment of the insulin receptor substrate (IRS). This activates phosphoinositide-3-kinase (PI3K) and subsequently Akt kinase.
*   **Transcriptional Repression:** Activated Akt kinase phosphorylates and inactivates the transcription factor FOXO1. Normally, FOXO1 stimulates the expression of key gluconeogenic enzymes like glucose-6-phosphatase (G6Pase) and [[phosphoenolpyruvate carboxykinase]] (PEPCK). By inactivating FOXO1, insulin represses the transcription of these enzymes, preventing the futile cycle of glucose production.
*   **Substrate Deprivation:** Insulin also promotes protein synthesis and inhibits proteolysis in skeletal muscle, effectively cutting off the supply of circulating amino acids to the liver for gluconeogenesis.

#### 2. Stimulation by Glucagon (The Fasting/Interdigestive State)
Glucagon is secreted by the [[alpha cells]] of the Islets of Langerhans in response to [[Hypoglycemia in neonate|hypoglycemia]] or high circulating amino acids. It is a major stimulator of gluconeogenesis.
*   **Intracellular Signaling Mechanism:** Glucagon binds to a G-protein-coupled receptor on the hepatocyte membrane, activating adenylyl cyclase. This elevates intracellular [[cyclic AMP]] (cAMP), which subsequently activates protein kinase A (PKA).
*   **Enzymatic Activation:** PKA phosphorylates target enzymes, shifting hepatic metabolism away from glycolysis and [[glycogenesis]] toward [[glycogenolysis]] and gluconeogenesis. 
*   **Amino Acid Utilization:** Glucagon directly promotes the extraction of amino acids from the portal blood and accelerates their conversion into glucose.

### Pancreatic Hormonal Balance Overview
| Hormone | Source Cell | Primary Stimulus | Second Messenger Pathway | Effect on Gluconeogenesis |
| :--- | :--- | :--- | :--- | :--- |
| **Insulin** | Beta cells | [[Diabetes Mellitus\|Hyperglycemia]] | Tyrosine kinase $\rightarrow$ IRS $\rightarrow$ PI3K $\rightarrow$ Akt | **Inhibits** (via FOXO1 inactivation) |
| **Glucagon** | Alpha cells | Hypoglycemia, Amino acids | [[G Proteins\|G-protein]] $\rightarrow$ Adenylyl cyclase $\rightarrow$ cAMP $\rightarrow$ PKA | **Stimulates** (increases enzyme activity) |

### Role of Extra-Pancreatic Counter-Regulatory Hormones
While the endocrine pancreas is the central governor, stress and fasting trigger other hormones to act synergistically with glucagon to maintain glucose homeostasis:
*   **[[Catecholamines]] ([[Epinephrine]] and [[Norepinephrine]]):** Released from the [[adrenal medulla]] during "fight-or-flight" responses or severe hypoglycemia. They stimulate hepatic gluconeogenesis primarily via beta-2 adrenergic receptors (increasing cAMP). 
*   **[[Glucocorticoids]] ([[Cortisol]]):** Secreted by the [[adrenal cortex]], cortisol has a permissive and direct effect on gluconeogenesis. It mobilizes amino acids from extrahepatic tissues (protein catabolism) and stimulates the gene expression of hepatic gluconeogenic enzymes.
*   **[[Growth Hormone]]:** Secreted by the anterior pituitary, it acts as an insulin-antagonist in peripheral tissues and supports hepatic glucose production.

*Mnemonic to remember the hormones that STIMULATE Gluconeogenesis:*
**G**lucose **C**an **E**levate **N**ow!
*   **G**lucagon / **G**lucocorticoids
*   **C**atecholamines
*   **E**pinephrine
*   **N**orepinephrine

### Clinical & Applied Aspects

#### Diabetes Mellitus
In [[Diabetes Mellitus]] (both Type 1 Diabetes and Type 2 Diabetes), there is either an absolute lack of insulin or profound [[Metabolic Syndrome|insulin resistance]]. 
*   Because insulin normally suppresses gluconeogenesis, its absence or ineffectiveness leads to a loss of this suppression.
*   Concurrently, there is often a relative or absolute glucagon excess.
*   This hormonal imbalance causes the liver to continuously produce glucose via unchecked gluconeogenesis and glycogenolysis, even in the presence of already elevated blood glucose. This uninhibited hepatic glucose output is a primary driver of fasting hyperglycemia in diabetic patients.

#### Pharmacological Intervention: Biguanides
*   **[[Anti-Diabetic Drugs|Metformin]]:** A first-line oral hypoglycemic drug belonging to the [[biguanides]] class used in the treatment of [[Type 2 Diabetes Mellitus]]. 
*   *Mechanism of Action:* Metformin acts primarily by decreasing hepatic glucose production. It accomplishes this by directly inhibiting hepatic gluconeogenesis, thereby lowering both basal and postprandial plasma glucose levels without increasing insulin secretion (which minimizes the risk of drug-induced hypoglycemia).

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
