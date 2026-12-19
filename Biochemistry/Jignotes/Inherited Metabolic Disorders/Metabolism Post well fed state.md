---
status: pending
tags: []
subject: Biochemistry
topic: Inherited Metabolic Disorders
up: 541
---

# Metabolism Post well fed state

### Overview of the Well-Fed (Absorptive) State

The well-fed state or absorptive phase is the metabolic period that occurs approximately 2 to 4 hours after the ingestion of a normal meal. It is primarily an anabolic window characterized by the digestion and absorption of nutrients, leading to a transient increase in plasma levels of [[glucose]], [[amino acids]], and [[triacylglycerols]] (TAGs). 

The primary goal of the body during this phase is the **storage metabolism** and replenishment of fuel reserves. During this period, virtually all tissues utilize glucose as their primary fuel source.

> [!warning] Diagram Alert
> flowchart showing the influx of dietary glucose amino acids and chylomicrons from the intestine distributing to the liver adipose tissue and skeletal muscle during the fed state

---

### Hormonal Profile and Regulation

The metabolic profile of the fed state is dominated by a high [[insulin]] to [[glucagon]] ratio. 

#### Mechanism of Insulin Secretion
The secretion of insulin from the pancreatic beta cells is tightly regulated by blood glucose levels (triggered when blood glucose > 70 mg/dL or > 3.9 mmol/L). 
1. **Glucose Entry:** Glucose enters the pancreatic beta cells via [[Glucose Transporters|GLUT-2]] transporters (which have a high Km and low affinity, acting as glucose sensors).
2. **Phosphorylation:** Glucose is phosphorylated by glucokinase.
3. **ATP Production:** Metabolism of glucose increases the intracellular ATP/ADP ratio.
4. **Channel Closure:** High ATP levels cause the closure of ATP-sensitive potassium channels.
5. **Depolarization:** The cell membrane depolarizes, leading to the opening of voltage-gated calcium channels.
6. **Calcium Influx:** Influx of [[calcium]] triggers the exocytosis of insulin-containing vesicles. 
*Note: [[C-peptide]] is co-secreted with insulin and serves as a highly reliable clinical marker for assessing endogenous insulin secretion.*

#### Mechanism of Insulin Action
* **Covalent Modification:** Insulin promotes the activation of protein phosphatase, which **dephosphorylates** key regulatory enzymes. Most metabolic enzymes active in the fed state are active in their dephosphorylated form (e.g., [[glycogen synthase]], pyruvate dehydrogenase, [[acetyl-CoA carboxylase]]).
* **Gene Transcription:** It upregulates the transcription of enzymes like glucokinase and promotes the synthesis of [[lipoprotein lipase]].
* **Translocation:** Stimulates the translocation of GLUT-4 transporters to the cell membranes of skeletal muscle and adipose tissue.

**Mnemonic to remember insulin's anabolic actions:**
**"In the FED state, insulin makes you FAT & GLAD"**
* **F**atty acid synthesis ([[lipogenesis]])
* **A**mino acid uptake (Protein synthesis)
* **T**riacylglycerol storage
* **G**lycogenesis (Glycogen storage)
* **L**ipoprotein lipase activation
* **A**erobic [[glycolysis]]
* **D**ephosphorylation of enzymes

---

### Organ-Specific Metabolism in the Fed State

#### 1. The Liver
The liver acts as the central metabolic hub, smoothing out fluctuations in nutrient availability. Glucose uptake into the liver is mediated by GLUT-2 (insulin-independent) and trapped by glucokinase (insulin-induced).

* **Carbohydrate Metabolism:** 
  * **Glycolysis:** Promoted to convert glucose to [[pyruvate]] and eventually acetyl-CoA for energy.
  * **[[Glycogenesis]]:** Excess glucose is converted to glucose-6-phosphate and stored as [[glycogen]].
  * **[[Hexose Monophosphate Shunt]] (HMP Shunt):** Shunts glucose to produce [[NADPH]] (required for lipid synthesis) and [[pentoses]].
* **Lipid Metabolism:** 
  * **Lipogenesis:** When glycogen stores are saturated, excess glucose is directed toward fatty acid synthesis.
  * **TAG Synthesis:** Newly synthesized fatty acids are esterified into triacylglycerols and packaged into Very Low-Density Lipoprotein (VLDL) for transport to peripheral tissues.

#### 2. Adipose Tissue
* **Glucose Uptake:** Highly dependent on insulin-mediated GLUT-4 recruitment.
* **Lipid Storage:** Glucose provides the glycerol-3-phosphate backbone for TAG synthesis. 
* **Action of LPL:** Insulin stimulates endothelial lipoprotein lipase (LPL), which cleaves TAGs from circulating [[chylomicrons]] (from the diet) and [[Very low density Lipoprotein|VLDL]] (from the liver). The resulting [[free fatty acids]] are taken up by adipocytes and re-esterified for long-term storage.

#### 3. Skeletal Muscle
* **Glucose Uptake:** Uses insulin-dependent GLUT-4 transporters. 
* **Carbohydrate Metabolism:** Resting muscle utilizes glucose for energy and aggressively replenishes its glycogen stores via glycogenesis.
* **Protein Metabolism:** Takes up dietary amino acids (especially branched-chain amino acids) to repair and synthesize muscle proteins. 

#### 4. The Brain
* The brain operates almost exclusively on glucose under normal, well-fed conditions.
* It requires a continuous supply since it has no significant glycogen or TAG stores.
* Glucose transport into neurons is mediated by GLUT-3 (high affinity, lowest Km, ensuring constant uptake regardless of insulin levels).
* Glucose is completely oxidized via aerobic glycolysis and the [[Citric Acid Cycle|TCA cycle]] to produce ATP.

#### 5. Red Blood Cells (RBCs)
* Erythrocytes lack mitochondria and are entirely dependent on glucose as their sole fuel source at all times.
* They utilize GLUT-1 transporters.
* Energy is derived strictly via [[anaerobic glycolysis]], producing lactate as the end product, which is released into the bloodstream and recycled by the liver ([[Cori cycle]]).

---

### Summary of Metabolic Fuels in the Fed State

| **Organ/Tissue** | **Major Fuel Utilized in Fed State** | **Primary Pathway Activated** | **Glucose Transporter** |
| :--- | :--- | :--- | :--- |
| **Liver** | Glucose, Amino acids | Glycolysis, Glycogenesis, Lipogenesis | GLUT-2 |
| **Brain** | Glucose (100%) | Aerobic glycolysis, TCA cycle | GLUT-3, GLUT-1 |
| **Skeletal Muscle** | Glucose | Glycolysis, Glycogenesis | GLUT-4 |
| **Adipose Tissue** | Glucose | TAG synthesis (Esterification) | GLUT-4 |
| **Red Blood Cells** | Glucose | Anaerobic glycolysis | GLUT-1 |
| **[[Heart]]** | [[Fatty acids]], Glucose | [[Beta-oxidation]], Glycolysis | GLUT-4 |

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
