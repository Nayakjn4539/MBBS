---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 191
---

# Dietary Fibres

Dietary fibres are complex, non-digestible [[carbohydrates]] (primarily non-starch polysaccharides and non-carbohydrate polymers like lignin) present intact in plants. They are resistant to digestion and absorption in the human small intestine because humans lack the enzyme cellulase, which is necessary to hydrolyze the specific *beta-1,4 glycosidic linkages* found in these structures. 

#### Classification of Dietary Fibres
Dietary fibres are broadly classified into two categories based on their solubility in water:

1. **Insoluble Fibres (Crude Fibres)**
   * **Properties:** Do not dissolve in water. They adsorb water, swell up, and increase stool bulk. They are generally resistant to bacterial fermentation in the colon (especially lignin).
   * **Examples:** [[Cellulose]], Hemicellulose, Lignin.
   * **Sources:** Whole grains, brans, and vegetables.

2. **Soluble Fibres**
   * **Properties:** Dissolve in water to form viscous gels. They are completely or partially fermented by intestinal bacteria into short-chain fatty acids.
   * **Examples:** Pectins, Gums, Mucilages, Alginates.
   * **Sources:** Fruits (apples, berries), oats, and legumes.

> [!warning] Diagram Alert
> Flowchart depicting the classification of dietary fibres into soluble and insoluble types with their respective physiological actions in the gastrointestinal tract

#### Chemical Nature and Physiological Effects

| Fibre Type | Chemical Nature | Major Physiological Effects |
| :--- | :--- | :--- |
| **Cellulose** | Unbranched homopolymer of glucose (beta-1,4 linkages) | Retains water in feces, promotes peristalsis, increases bowel action. |
| **Hemicellulose** | Mixture of glycans (pentosans like xylose/arabinose and hexans) | Retains water in feces, increases bile acid excretion. |
| **Lignin** | Polymer of aromatic alcohols | Acts as an antioxidant, binds [[cholesterol]] and carcinogens, increases bile acid excretion. Neither digested nor fermented. |
| **Pectins** | Partially esterified rhamnogalacturonan | Absorbs water, forms gels, slows gastric emptying, binds [[bile acids]]. |
| **Gums / Alginates** | Polymannuronic acid | Slows gastric emptying, decreases rate of sugar uptake, lowers serum cholesterol. |

#### Physiological and Clinical Significance
Incorporating a high-fiber diet has profound health benefits and is associated with a reduced incidence of numerous chronic diseases.

* **Regulation of Gastrointestinal Motility:** Fibres absorb water (10-15 times their own weight), which increases stool bulk, softens the stool, and reduces stool transit time. This prevents [[constipation]], [[hemorrhoids]], and diverticulosis.
* **Hypocholesterolemic Effect:** Fibres (especially soluble ones) bind to [[bile salts]] and cholesterol in the intestinal lumen. This prevents their reabsorption via the [[enterohepatic circulation]], forcing the liver to utilize more systemic cholesterol to synthesize new bile acids, thereby effectively lowering plasma cholesterol and [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]]. This reduces the risk of [[atherosclerosis]] and coronary heart disease.
* **Improvement of Glucose Tolerance:** Viscous gels formed by soluble fibers slow down gastric emptying and delay the intestinal absorption of glucose. This blunts the post-prandial spikes in [[Blood glucose homeostasis|blood glucose]] and reduces insulin secretion, making it highly beneficial in the management of [[Diabetes mellitus]].
* **Weight Management and Satiety:** Fiber provides bulk to the diet and a sensation of stomach fullness (satiety) without adding excess calories. This makes it a crucial component of weight-reducing diets for obesity.
* **Cancer Prevention:** By diluting potential carcinogens in the gut and speeding their transit through the colon, dietary fibres significantly reduce the risk of colon cancer and rectal cancer.
* **Prebiotic Function:** Certain fibres promote the colonization and growth of beneficial probiotic bacteria in the large intestine.

> **Mnemonic for the benefits of Dietary Fibre:**
> **FIBRE**
> **F**eeling of fullness (Promotes satiety for weight loss)
> **I**mproves glucose tolerance (Helps in Diabetes)
> **B**inds bile salts and cholesterol (Lowers risk of Heart Disease)
> **R**educes transit time & colon cancer risk
> **E**ases bowel movements (Prevents constipation & diverticulosis)

#### Adverse Effects of Excessive Fibre Intake
* **Mineral Deficiency:** High intakes of dietary fiber can trap and bind essential cations and mineral elements (like calcium, zinc, and iron), preventing their proper absorption and potentially leading to nutritional deficiencies. 
* **Gastrointestinal Distress:** When consumed in massive excess, fibres can irritate the intestinal mucous membrane, leading to osmotic diarrhea, flatulence, abdominal cramps, or a spastic type of constipation.

#### Nutritional Requirements
* **Recommended Daily Allowance (RDA):** Approximately **30 to 40 grams per day** (or ~40 g per 2000 kcal/day). 
* **Energy Yield:** Because they are largely indigestible by human enzymes, their caloric contribution is extremely low (0 to 2 kcal/g, primarily from bacterial fermentation products).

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
