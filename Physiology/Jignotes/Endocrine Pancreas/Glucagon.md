---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 918
---

# Glucagon

### Source and Structure
Glucagon is a prominent catabolic hormone, often referred to as the "hormone of energy release" [].
*   **Source:** It is secreted primarily by the [[alpha cells]] (A cells) of the [[islets of Langerhans]] in the endocrine pancreas, which constitute about 20-25% of the islet cell mass [,]. It is also secreted in the intestine as enteroglucagon and acts as a neurotransmitter in some parts of the brain [].
*   **Structure:** It is a linear polypeptide hormone containing 29 amino acids with a molecular weight of 3,485 []. 

### Synthesis
Glucagon is synthesized through the cleavage of a larger precursor molecule [].
*   **Pathway:** Preproglucagon $\rightarrow$ Proglucagon $\rightarrow$ Glucagon [].
*   **Tissue-Specific Processing:** Preproglucagon is the product of a single mRNA but undergoes differential processing depending on the tissue [].
    *   **In Pancreatic Alpha Cells:** Processed primarily into glucagon and major proglucagon fragment (MPGF) [].
    *   **In Intestinal L Cells:** Processed primarily into glicentin (which has some glucagon activity), glucagon-like peptide 1 (GLP-1), and glucagon-like peptide 2 (GLP-2) [].

> [!warning] Diagram Alert
> Flowchart depicting the synthesis of glucagon from preproglucagon and tissue-specific cleavage in alpha cells versus L cells

### Mechanism of Action
The primary mechanism of action of glucagon is via the **adenylyl cyclase-cAMP pathway** []. This signaling cascade is highly amplified, allowing a few micrograms of glucagon to profoundly increase blood glucose levels within minutes [].
1.  Glucagon binds to a specific [[G Proteins|G-protein coupled receptor]] on the target [[cell membrane]] [].
2.  This activates a stimulating G protein, which in turn activates the enzyme adenylyl cyclase [].
3.  Adenylyl cyclase catalyzes the conversion of ATP into the second messenger [[cyclic AMP]] (cAMP) [].
4.  [[Adenylyl Cyclase-cAMP System|cAMP]] activates a protein kinase regulator protein, which then activates protein kinase A [].
5.  This kinase activates phosphorylase b kinase [].
6.  Phosphorylase b kinase converts inactive phosphorylase b into active phosphorylase a [].
7.  Active phosphorylase a promotes the degradation of [[glycogen]] into glucose-1-phosphate [].
8.  Glucose-1-phosphate is dephosphorylated, and free [[glucose]] is released from the [[Bilirubin Metabolism|hepatocytes]] into the bloodstream [].

> [!warning] Diagram Alert
> Schematic of the Adenylyl cyclase-cAMP second messenger cascade activated by glucagon binding to its receptor on a hepatocyte

### Physiological Actions
Glucagon is a prodiabetogenic and proketogenic hormone that exerts actions diametrically opposed to [[insulin]] []. 

*   **Carbohydrate Metabolism:** It acts primarily on the liver to increase blood glucose levels.
    *   Stimulates [[glycogenolysis]] via the phosphorylase cascade [].
    *   Stimulates [[gluconeogenesis]] by increasing the extraction of [[amino acids]] from the blood and converting them to glucose []. 
*   **Lipid Metabolism:** 
    *   Stimulates [[hormone-sensitive lipase]] in adipose tissue, leading to massive [[lipolysis]] and release of [[free fatty acids]] (FFAs) into the blood [].
    *   In the liver, excess FFAs are converted into [[ketone bodies]], demonstrating a strong **ketogenic action** [].
*   **Protein Metabolism:** Increases proteolysis to supply amino acids for gluconeogenesis [].
*   **Calorigenic Action:** In the presence of [[thyroxine]] (T4) and [[cortisol]], glucagon causes hepatic deamination of amino acids, which increases heat production (calorigenesis) [,].
*   **Cardiovascular System:** In supraphysiological doses, glucagon exerts a positive inotropic effect on the [[heart]], increasing myocardial contractility, and accelerates AV conduction [,]. It is sometimes used in the treatment of certain heart diseases [].
*   **Effects on Other Hormones:** Glucagon stimulates the secretion of [[growth hormone]], insulin, and [[somatostatin]] []. 

### Regulation of Secretion
The secretion of glucagon is strictly regulated to prevent [[Hypoglycemia in neonate|hypoglycemia]] and maintain energy balance during fasting or stress. 

**Mnemonic for Stimulators:** **SHACES**
*   **S**tress / Sympathetic stimulation
*   **H**ypoglycemia
*   **A**mino acids (high levels)
*   **C**CK (Cholecystokinin) / Cortisol
*   **E**xercise
*   **S**tarvation (Fasting)

| Stimulators (Increase Secretion) | Inhibitors (Decrease Secretion) |
| :--- | :--- |
| Hypoglycemia (Decreased blood glucose) [] | [[Diabetes Mellitus\|Hyperglycemia]] (Increased blood glucose) [] |
| High blood amino acids (esp. glucogenic: alanine, serine, glycine) [,] | Insulin [] |
| Gastrointestinal hormones: [[Cholecystokinin#Cholecystokinin\|Cholecystokinin]] (CCK), [[gastrin]] [,] | Somatostatin [] |
| Fasting / Starvation [] | [[Secretin]] [] |
| Exercise and Stress [,] | High free fatty acids (FFA) and ketones [] |
| Sympathetic stimulation ($\beta$-adrenergic) [,] | Parasympathetic stimulation (Acetylcholine) [] |
| Cortisol [,] | [[Gamma-Aminobutyric Acid\|GABA]] and Phenytoin [] |

### The Insulin-Glucagon Ratio (I/G Ratio)
Because insulin is the hormone of energy storage and glucagon is the hormone of energy release, their molar ratio in the plasma dictates the metabolic state of the body [].
*   **Normal Balanced Diet:** I/G ratio is approximately 3 [,].
*   **Overnight Fasting:** I/G ratio decreases to about 1 to promote hepatic glucose production [,].
*   **Prolonged Fasting/Starvation:** I/G ratio drops to as low as 0.4 [,].
*   **Glucose Infusion/Large Carbohydrate Meal:** I/G ratio rises up to 30 to 70 [,].

### Applied Aspects: Glucagonoma
A glucagonoma is a rare alpha cell tumor in the [[pancreas]] that excessively secretes glucagon [].
*   **Clinical Features:** 
    *   Hyperglycemia presenting as secondary [[diabetes mellitus]] [].
    *   Significant weight loss [].
    *   Skin rashes (classically recognized as necrolytic migratory erythema) [].
    *   Mouth ulcers and severe [[Epidemiology & control of acute diarrheal disease|diarrhea]] [].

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
