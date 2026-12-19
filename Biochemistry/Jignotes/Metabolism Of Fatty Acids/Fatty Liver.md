---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 373
---

# Fatty Liver

### Definition and Pathophysiology
Fatty liver (hepatic steatosis) refers to the excessive accumulation of lipids, primarily [[triacylglycerols]] (TAG), within the [[Bilirubin Metabolism|hepatocytes]]. While a normal liver contains approximately 5% lipids (mostly phospholipids), pathological conditions can cause lipid levels to rise to 25-30% of the liver's weight. 

Because the liver is a central metabolic clearinghouse rather than a lipid storage organ, fat accumulation indicates an imbalance between the pathways of lipid synthesis/uptake and the pathways of lipid oxidation/export. The excessive TAGs form intracellular fat droplets that can eventually displace the nucleus, leading to cell damage (karyorrhexis) and cell lysis.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of fatty liver from increased fatty acid mobilization to decreased VLDL secretion

### Classification of Fatty Liver
The biochemical mechanisms leading to fatty liver can be broadly categorized into five theoretical types based on the specific metabolic defect:

1. **Type 1 (Overfeeding of fat):** Increased influx of dietary [[chylomicrons]] leading to excess TAG deposition in the liver.
2. **Type 2 (Oversynthesis of fats from carbohydrates):** Excessive intake of carbohydrates overloads [[glycogen]] stores, shunting the surplus into [[lipogenesis]] (fatty acid and TAG synthesis).
3. **Type 3 (Overmobilization from depot to liver):** Considered a "physiological" fatty liver. Increased lipolysis in adipose tissue floods the liver with [[free fatty acids]] (FFA) faster than they can be oxidized or exported. Commonly seen in [[starvation]] and [[diabetes mellitus]].
4. **Type 4 (Under-mobilization from liver to depot):** Considered a "pathological" fatty liver. Caused by a deficiency in the synthesis or secretion of Very Low-Density Lipoprotein ([[Very low density Lipoprotein|VLDL]]), often due to a lack of [[apolipoproteins]], [[phospholipids]], or [[lipotropic factors]].
5. **Type 5 (Underutilization in the liver):** Rare type caused by a failure to oxidize fatty acids, such as in [[pantothenic acid]] deficiency (decreasing CoA-SH availability) or poisoning by rare earth elements.

### Major Etiological Causes and Biochemical Mechanisms

The accumulation of fat in the liver is driven by highly specific metabolic derangements:

*   **Chronic Alcoholism:** This is the most common cause of fatty liver. The oxidation of ethanol by alcohol dehydrogenase and aldehyde dehydrogenase generates massive amounts of NADH. The resulting high NADH/NAD+ ratio suppresses the tricarboxylic acid cycle (TCA cycle), shunts [[oxaloacetate]] to malate, and strongly promotes the esterification of free fatty acids into triacylglycerols. 
*   **Uncontrolled Diabetes Mellitus & Starvation:** Insulin deficiency or resistance leads to unchecked activity of [[hormone-sensitive lipase]] in adipose tissue. The liver is overwhelmed by the massive influx of mobilized free fatty acids, which exceed the liver's capacity to package them into VLDL particles. 
*   **Protein-Calorie Malnutrition ([[Kwashiorkor]]):** Dietary protein deficiency impairs the synthesis of apolipoprotein B-100 (apo B-100), which is structurally required to assemble and export VLDL.
*   **Hepatotoxins and Drugs:** 
    *   **Carbon tetrachloride (CCl4):** Directly damages the liver and interferes with the synthesis and conjugation of apolipoproteins, blocking VLDL secretion.
    *   **Ethionine:** Competes with [[methionine]], trapping adenine and forming S-adenosyl ethionine. This sharply depletes ATP, halting the protein synthesis required for lipoprotein assembly.
    *   **Orotic acid:** Blocks the synthesis of apolipoprotein B and interferes with glucosamine incorporation into VLDL.
    *   **Others:** Puromycin, [[arsenic]], [[phosphorus]], and [[lead]].

### Factors Causing vs. Preventing Fatty Liver

| Factors Promoting Fat Deposition (Causes Fatty Liver) | Factors Promoting Fat Removal (Prevents Fatty Liver) |
| :--- | :--- |
| Increased mobilization of free fatty acids from adipose tissue | Adequate synthesis of Very Low-Density Lipoprotein (VLDL) |
| Increased de novo lipogenesis from excess carbohydrates | Normal rate of [[Hepatic Fatty Acid Oxidation\|fatty acid oxidation]] (Î²-oxidation) |
| Impaired synthesis of apolipoproteins (e.g., apo B-100, apo C) | Secretion of [[bile salts]] |
| Impaired synthesis of phospholipids | Presence of adequate lipotropic factors |
| Hepatotoxic injury | Intact secretory mechanisms of the hepatocytes |

### Lipotropic Factors
Lipotropic factors are specialized dietary substances that prevent or reverse the accumulation of abnormal fat (triacylglycerols) in the liver. A deficiency in these factors directly contributes to Type 4 fatty liver.

*   **Primary Lipotropic Agents:** Choline, methionine, betaine, and inositol. 
*   **Secondary Lipotropic Agents:** [[Folic Acid|Folic acid]] and [[Vitamin B12\|vitamin B12]] (assist in the synthesis of methionine and choline via transmethylation).
*   **Protective Antioxidants:** [[Vitamin E]] and [[selenium]] act as antioxidants to prevent lipid peroxidation and hepatic necrosis.
*   **[[Omega-3 Fatty Acid|Omega-3 fatty acids]]:** Found in marine oils, they exhibit a protective effect against fatty liver.

**Mechanism of Action:** Choline and inositol are obligate structural components of phospholipids (like lecithin). Phospholipids are absolutely essential for the assembly of the lipoprotein membrane that packages TAGs into VLDL for export out of the liver. Methyl donors like methionine and betaine are required to synthesize endogenous choline. 

> **Mnemonic for Lipotropic Factors:**
> **C**ats **M**ake **B**rilliant **I**nvestigators **F**or **V**ital **E**vidence
> (**C**holine, **M**ethionine, **B**etaine, **I**nositol, **F**olic acid, **V**itamin B12, **E** (Vitamin E))

### Clinical Progression and Complications
If the underlying metabolic imbalance is not corrected, fatty liver progresses through increasingly severe stages:
1. **[[Non-alcoholic fatty liver disease]] (NAFLD):** Reversible accumulation of fat droplets in hepatocytes.
2. **Non-alcoholic steatohepatitis (NASH):** Fat accumulation triggers a chronic inflammatory response and cellular injury.
3. **Hepatic Fibrosis & Cirrhosis:** Persistent inflammation leads to collagen deposition, scarring, and irreversible distortion of liver architecture (cirrhosis).
4. **End-Stage Complications:** Eventually progresses to overt hepatic failure and significantly increases the risk of [[hepatocellular carcinoma]].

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
