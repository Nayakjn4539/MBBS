---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 406
---

# High Density Lipoprotein

### High Density Lipoprotein (HDL) 

High density lipoprotein (HDL) is a critical class of plasma lipoproteins responsible for the transport of [[cholesterol]] from peripheral tissues back to the liver for excretion. Because of its protective role against cardiovascular diseases, it is commonly referred to as "good cholesterol."

#### General Characteristics and Composition
HDL is the smallest and most dense of all lipoproteins due to its high protein content and relatively low triacylglycerol content.

| Feature | Characteristic |
| :--- | :--- |
| **Density** | 1.063-1.210 g/mL |
| **Diameter** | 5-15 nm |
| **Electrophoretic Mobility** | Alpha (Î±-lipoprotein) |
| **Protein Content** | 32-57% |
| **Lipid Content** | 43-68% (Predominantly [[phospholipids]] and cholesterol) |
| **Major Apolipoproteins** | apolipoprotein A-I (Apo A-I), Apo A-II, Apo C-I, Apo C-II, Apo C-III, Apo D, Apo E |

#### Major Functions of HDL
1. **[[Reverse Cholesterol Transport]] (RCT):** HDL removes excess cholesterol from peripheral cells (including [[macrophages]] in the arterial wall) and transports it to the liver where it can be converted into [[bile acids]] or excreted directly into [[bile]]. 
2. **Circulating Reservoir for Apolipoproteins:** HDL acts as a plasma reservoir for apolipoprotein C-II (an activator of [[lipoprotein lipase]]) and apolipoprotein E (a ligand for hepatic receptors). It donates these to [[chylomicrons]] and [[very low density lipoprotein]] (VLDL) to facilitate their metabolism.
3. **Anti-atherogenic & Antioxidant Role:** HDL prevents the oxidation of [[low density lipoprotein]] (LDL) via its associated paraoxonase activity. It also stimulates [[prostacyclin]] synthesis in endothelial cells, which inhibits [[Platelets|platelet aggregation]] and thrombus formation.

---

#### Synthesis and Metabolism of HDL
The metabolism of HDL is a dynamic process involving constant remodeling of the particle in the plasma.

> [!warning] Diagram Alert
> flowchart showing the reverse cholesterol transport pathway from peripheral tissues to the liver via HDL

1. **Synthesis of Nascent HDL:**
   * nascent HDL is synthesized by the liver and intestine.
   * It is secreted as a discoidal particle composed of a phospholipid bilayer, free cholesterol, and apolipoprotein A-I.
   
2. **Cholesterol Efflux from Tissues:**
   * The discoidal nascent HDL interacts with peripheral cells.
   * Cellular free cholesterol is effluxed out of the cells to HDL, a process mediated by the ATP-binding cassette transporter A1 (ABCA1) and ATP-binding cassette transporter G1 (ABCG1).

3. **Esterification and Maturation (The HDL Cycle):**
   * Free cholesterol on the surface of HDL is rapidly esterified by the plasma enzyme [[lecithin-cholesterol acyltransferase]] (LCAT).
   * **LCAT** is activated by apolipoprotein A-I.
   * The highly hydrophobic cholesteryl esters move into the core of the particle, transforming the flat, discoidal HDL into a spherical, cholesteryl ester-poor particle called **[[High Density Lipoprotein|HDL3]]**.
   * As it continues to collect more cholesterol, HDL3 enlarges to become the cholesteryl ester-rich **HDL2**.

4. **Transfer of Lipids:**
   * The [[cholesteryl ester transfer protein]] (CETP) facilitates the transfer of cholesteryl esters from HDL2 to [[Very low density Lipoprotein\|VLDL]], [[High Density Lipoprotein\|IDL]], and LDL in exchange for triacylglycerol. 
   * This relieves product inhibition of LCAT and allows HDL to take up more cholesterol.
   * Hepatic lipase and endothelial lipase subsequently hydrolyze the triacylglycerol and phospholipids in HDL2, converting it back to the smaller HDL3 (completing the HDL cycle).

5. **Hepatic Uptake and Excretion:**
   * Mature HDL particles bind to the [[scavenger receptor B1]] (SR-B1) on the surface of hepatocytes.
   * Unlike LDL, the entire HDL particle is *not* endocytosed. Instead, the scavenger receptor B1 mediates the *selective uptake* of cholesteryl esters into the liver.
   * The depleted HDL particle dissociates and re-enters the circulation to scavenge more cholesterol.

---

#### Clinical Significance and Associated Disorders

* **Atherosclerosis and Coronary Heart Disease (CHD):** 
  There is a strong inverse relationship between plasma HDL levels and the incidence of coronary artery disease and [[Myocardial Infarction)|myocardial infarction]]. HDL promotes the removal of cholesterol from macrophages, preventing them from becoming lipid-engorged foam cells that form atherosclerotic plaques.
  * *Goal Levels:* HDL < 40 mg/dL is a major risk factor. HDL > 60 mg/dL is considered highly protective.

* **Tangier Disease (Familial Alpha-Lipoprotein Deficiency):**
  * *Defect:* Autosomal recessive mutation in the ABCA1 transporter gene.
  * *Mechanism:* Prevents the efflux of cholesterol from cells to HDL. As a result, poorly lipidated Apo A-I is rapidly degraded, leading to near-zero plasma HDL levels.
  * *Clinical Features:* Massive accumulation of cholesterol in the reticuloendothelial system, enlarged orange-yellow tonsils (pathognomonic), [[Chronic Liver Disease|hepatosplenomegaly]], and intermittent peripheral neuropathy.

* **LCAT Deficiency:**
  * *Defect:* Complete or partial deficiency of lecithin-cholesterol acyltransferase.
  * *Clinical Features:* Results in accumulation of unesterified cholesterol in tissues, progressive corneal opacification (corneal clouding), hemolytic anemia, and progressive renal failure.

* **[[Abetalipoproteinemia]]:**
  * While this disease primarily lacks Apo B-containing lipoproteins (Chylomicrons, VLDL, LDL), HDL is the only major lipoprotein remaining in plasma for these patients.

> **Mnemonic for HDL:**
> Remember **H**DL = **H**ealthy / **H**elpful cholesterol. (It carries cholesterol *away* from the heart to the liver).
> Remember **L**DL = **L**ethal / **L**ousy cholesterol. (It leaves cholesterol in the blood vessels).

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
