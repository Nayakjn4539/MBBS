---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 399
---
# Exogenous Triglycerides

Exogenous triglycerides refer to the dietary fats (lipids) consumed in the food we eat, as opposed to endogenous triglycerides which are synthesized primarily by the liver. The transport and metabolism of these dietary lipids heavily rely on a specific class of lipoproteins known as [[chylomicrons]].

#### 1. Digestion and Absorption
*   **Digestion:** The process begins slightly in the stomach via lingual lipase and gastric lipase, but the majority of digestion occurs in the small intestine. Here, [[bile salts]] from the gallbladder emulsify the fats, and pancreatic lipase (along with colipase) degrades the [[triacylglycerols]] (TAGs) into 2-monoacylglycerol and [[free fatty acids]].
*   **Absorption:** These digested products form mixed micelles that facilitate their absorption into the intestinal mucosal cells ([[Absorption of Carbohydrates|enterocytes]]). 
*   *Note:* Short- and medium-chain fatty acids bypass this complex packaging and enter the portal circulation directly.

#### 2. Resynthesis and Packaging (Nascent Chylomicrons)
*   Inside the enterocytes, free fatty acids and 2-monoacylglycerol are re-esterified to form triacylglycerols.
*   These TAGs, along with [[cholesterol]], [[phospholipids]], and fat-soluble vitamins, are packaged into **nascent chylomicrons**.
*   The essential structural protein added during this assembly is [[Apolipoproteins|Apolipoprotein B-48]] (Apo B-48), synthesized exclusively in the intestine.
*   The assembly requires the microsomal triglyceride transfer protein (MTP).
*   These bulky particles are secreted into the lymphatic system (lacteals) and eventually enter the systemic blood circulation via the thoracic duct.

#### 3. Maturation in Circulation
Once in the bloodstream, nascent chylomicrons collide with High-density lipoprotein (HDL) particles. HDL donates two crucial apolipoproteins to the chylomicron, rendering it "mature":
1.  **Apolipoprotein C-II (Apo C-II):** Acts as an essential cofactor/activator for [[lipoprotein lipase]].
2.  **Apolipoprotein E (Apo E):** Serves as a ligand for the clearance of the remnant particle by the liver.

#### 4. Hydrolysis by Lipoprotein Lipase (LPL)
*   Lipoprotein lipase (LPL) is an extracellular enzyme anchored to the capillary endothelium of skeletal muscle, [[cardiac muscle]], and adipose tissue.
*   Activated by **Apo C-II**, LPL rapidly hydrolyzes the core triacylglycerols of the circulating chylomicrons into free fatty acids and [[glycerol]].
*   **Fate of products:**
    *   *Free Fatty Acids:* Taken up by adjacent muscle cells for energy (ATP production via beta-oxidation) or by adipocytes to be re-esterified and stored as fat.
    *   *Glycerol:* Travels through the blood to the liver, where it is used for [[gluconeogenesis]] or lipid synthesis.

#### 5. Clearance of Chylomicron Remnants
*   As >90% of the TAG core is depleted, the particle shrinks and becomes a chylomicron remnant.
*   It returns its **Apo C-II** back to [[High Density Lipoprotein|HDL]] but retains **Apo E** and **Apo B-48**.
*   The liver removes these remnants from the circulation via receptor-mediated endocytosis. The hepatic LDL receptors and LDL receptor-related protein (LRP) specifically recognize and bind to the **Apo E** on the remnant.
*   Inside the [[Bilirubin Metabolism|hepatocytes]], the remaining lipids and proteins are degraded by lysosomal enzymes.

> [!warning] Diagram Alert
> Flowchart illustrating the pathway of exogenous triglyceride transport from the intestine via chylomicrons, interaction with LPL at peripheral tissues, and final clearance of chylomicron remnants by the liver

---

### Key Apolipoproteins in Exogenous Lipid Transport

| Apolipoprotein | Source | Function in Exogenous Pathway |
| :--- | :--- | :--- |
| **Apolipoprotein B-48** | Enterocytes | Essential structural component; required for chylomicron assembly and secretion. |
| **Apolipoprotein C-II** | HDL | Activates lipoprotein lipase (LPL) to unload triglycerides to peripheral tissues. |
| **Apolipoprotein E** | HDL | Acts as a ligand for hepatic receptors to ensure clearance of chylomicron remnants. |

> **Mnemonic for Chylomicron Apolipoproteins:**
> *   **B-48** is for the **B**owel (intestine).
> *   **C-II** is for **C**leaving lipids (activates LPL).
> *   **E** is for **E**ntry into the liver (remnant clearance).

---

### Clinical Correlations & Disorders

#### 1. Type I Hyperlipoproteinemia (Familial Chylomicronemia Syndrome)
*   **Defect:** Autosomal recessive deficiency of either lipoprotein lipase or its co-factor, Apolipoprotein C-II.
*   **Pathophysiology:** Inability to hydrolyze exogenous TAGs leads to massive accumulation of chylomicrons in the plasma (fasting TAGs often >1000 mg/dL).
*   **Clinical Features:** Plasma looks milky/creamy. Patients present in childhood with recurrent [[acute pancreatitis]], eruptive xanthomas, and lipemia retinalis. It does *not* significantly increase the risk of premature coronary heart disease.

#### 2. Type III Hyperlipoproteinemia (Familial Dysbetalipoproteinemia)
*   **Defect:** Genetic mutation yielding defective Apolipoprotein E (commonly the Apo E2/E2 phenotype).
*   **Pathophysiology:** The liver cannot recognize and clear chylomicron remnants and IDL (VLDL remnants), causing them to accumulate in the blood.
*   **Clinical Features:** Elevated cholesterol and triglycerides. Characterized by pathognomonic palmar xanthomas (orange-yellow creases in hands) and tuberoeruptive xanthomas. High risk for premature [[atherosclerosis]].

#### 3. [[Abetalipoproteinemia]]
*   **Defect:** Loss-of-function mutation in the microsomal triglyceride transfer protein (MTP) gene.
*   **Pathophysiology:** MTP is required to load lipids onto Apo B-48 (and Apo B-100). Without it, enterocytes cannot assemble or secrete chylomicrons (and the liver cannot secrete [[Very low density Lipoprotein|VLDL]]). 
*   **Clinical Features:** Severe fat malabsorption, steatorrhea, failure to thrive. Marked deficiency in fat-soluble vitamins (especially [[Vitamin E]]), leading to spinocerebellar degeneration, pigmentary retinopathy, and presence of acanthocytes (spiky red blood cells).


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
