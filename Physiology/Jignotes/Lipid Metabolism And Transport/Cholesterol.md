---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 727
---

# Cholesterol

### Definition and Properties
Cholesterol is a highly fat-soluble, sterol-based organic molecule that is only slightly soluble in water. It is a vital structural and metabolic component of the human body. Because of its hydrophobic nature, it circulates in the blood bound to specialized transport proteins called [[lipoproteins]] rather than existing as a free molecule. It is specifically capable of forming esters with [[fatty acids]], creating cholesterol esters for storage and transport.

### Sources and Biosynthesis
Cholesterol in the body is derived from two primary sources:
1.  **Exogenous (Dietary) Source:** Obtained from animal-based foods (e.g., egg yolks, meat, liver, and dairy). It is absorbed slowly from the gastrointestinal tract and packaged into [[chylomicrons]] to enter the intestinal lymph.
2.  **Endogenous Synthesis:** Most cells can synthesize cholesterol to some extent, but the liver is the major site of biosynthesis. 
    *   **Pathway:** It is synthesized primarily from acetate (acetyl-CoA). 
    *   **Rate-Limiting Step:** The conversion of 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) to mevalonic acid by the enzyme [[HMG-CoA reductase]].
    *   **Regulation:** Cholesterol exerts a negative feedback loop to inhibit its own synthesis. High dietary cholesterol intake decreases hepatic synthesis by suppressing HMG-CoA reductase, while low dietary intake upregulates it.

> [!warning] Diagram Alert
> Flowchart showing the biosynthesis of cholesterol from acetate, highlighting the rate-limiting enzyme HMG-CoA reductase and negative feedback inhibition by cholesterol

### Functions of Cholesterol
*   **Structural Component of Membranes:** It is a key component of the [[plasma membrane]], acting as a "fluidity buffer" that maintains optimal membrane fluidity and stability.
*   **Precursor for Steroid Hormones:** The essential building block for the synthesis of all [[steroid hormones]] in the [[adrenal cortex]] (e.g., [[aldosterone]], [[cortisol]]) and the gonads (e.g., [[testosterone]], [[estrogen]], [[progesterone]]).
*   **Precursor for Bile Acids:** The liver converts cholesterol into [[bile acids]] and [[bile salts]], which are absolutely necessary for the emulsification, digestion, and absorption of dietary fats and fat-soluble vitamins.
*   **Precursor for Vitamin D:** Synthesized in the skin from 7-dehydrocholesterol upon exposure to ultraviolet light.

### Transport of Cholesterol
Because cholesterol is highly hydrophobic, it requires packaging into lipoproteins to travel through the aqueous environment of the bloodstream.

| Lipoprotein | Role in Cholesterol Transport | Clinical Significance |
| :--- | :--- | :--- |
| **[[Low Density Lipoprotein\|Low-density lipoprotein]] (LDL)** | Transports cholesterol from the liver to peripheral tissues. Binds to the [[High Density Lipoprotein\|LDL receptor]] on the plasma membrane to initiate receptor-mediated endocytosis. | Known as **"bad cholesterol"**. High levels are strongly atherogenic. |
| **High-density lipoprotein (HDL)** | Removes excess cholesterol from peripheral tissues (including [[macrophages]] and dead cells) and transports it back to the liver for excretion. | Known as **"good cholesterol"**. High levels are cardioprotective. |

### Excretion and Biliary Handling
The body cannot break down the sterol ring of cholesterol; therefore, it must be eliminated via the feces. 
*   **Secretion:** The liver secretes cholesterol directly into the [[bile]] or converts it into bile acids. The amount of cholesterol secreted in the bile daily generally exceeds the amount consumed in the diet.
*   **Micelle Formation:** To remain soluble in the aqueous bile, cholesterol forms mixed micelles with bile salts and [[phosphatidylcholine]] (lecithin). The normal ratio of bile acids to phosphatidylcholine to cholesterol in canalicular bile is approximately 10:3:1.

### Applied Physiology and Clinical Significance

#### 1. Atherosclerosis
Elevated levels of plasma cholesterol, particularly [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]], are a primary risk factor for [[atherosclerosis]]. 
*   **Pathogenesis:** Excess LDL permeates the vascular endothelium, becomes oxidized, and is ingested by macrophages. These macrophages transform into lipid-laden foam cells, leading to the formation of atherosclerotic plaques in the arterial walls. These plaques narrow the vessels, become rigid, and can rupture, triggering [[thrombosis]], [[Myocardial Infarction)|myocardial infarction]], or [[Stroke and Rheumatic Heart Disease|stroke]].
*   **Pharmacologic Management:**
    *   **[[HMG-CoA Reductase Inhibitors|Statins]]** (e.g., lovastatin): Competitively inhibit HMG-CoA reductase, drastically reducing endogenous cholesterol synthesis and upregulating hepatic LDL receptors to clear LDL from the blood.
    *   **[[Ezetimibe]]**: Inhibits the specific intestinal transporter (NPC1L1) that mediates the absorption of dietary and biliary cholesterol.

#### 2. Familial Hypercholesterolemia
A genetic disorder typically caused by mutations in the gene encoding the LDL receptor. The inability of cells to take up LDL results in dangerously high circulating levels of LDL cholesterol, leading to premature atherosclerosis and early-onset cardiovascular disease.

#### 3. Cholesterol Gallstones (Cholelithiasis)
Humans are uniquely susceptible to developing gallstones due to the high concentration of cholesterol in bile.
*   **Mechanism:** If the liver secretes too much cholesterol or not enough bile salts and phosphatidylcholine, the bile becomes supersaturated. Cholesterol precipitates out of the mixed micelles to form crystals, which grow into cholesterol gallstones.
*   **Risk Factors:** Highly prevalent in obese, middle-aged women, largely because estrogen increases hepatic cholesterol secretion. 

> **Mnemonic for Gallstone Risk Factors: The 4 F's**
> *   **F**emale (due to estrogen effects)
> *   **F**at (obesity increases cholesterol synthesis)
> *   **F**orty (middle-aged)
> *   **F**ertile (pregnancy increases estrogen levels)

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
