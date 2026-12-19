---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 407
---

# Reverse Cholesterol Transport

Reverse cholesterol transport (RCT) is the physiological pathway by which excess [[cholesterol]] is moved from peripheral tissues back to the liver for utilization, recycling, or excretion. Because the human body lacks the enzymatic machinery to completely degrade the steroid nucleus to carbon dioxide and water, this pathway is the *only* means of clearing excess cholesterol from the body and is highly cardioprotective against [[atherosclerosis]].

#### Key Components of Reverse Cholesterol Transport

| Component | Function / Role |
| :--- | :--- |
| **High-density lipoprotein (HDL)** | The primary vehicle for RCT. Dubbed the "good cholesterol," it acts as a circulating sponge to absorb peripheral cholesterol. |
| **[[Apolipoproteins\|Apolipoprotein A-I]] (Apo A-I)** | The major structural protein of HDL. It acts as a ligand for cellular receptors and is the obligate activator of the enzyme [[High Density Lipoprotein\|LCAT]]. |
| **ATP-binding cassette transporter A1 (ABCA1)** | A cellular membrane protein that actively pumps free cholesterol and [[phospholipids]] out of peripheral cells to lipid-poor Apolipoprotein A-I. |
| **[[Lecithin-cholesterol acyltransferase]] (LCAT)** | A plasma enzyme synthesized by the liver that converts free cholesterol into highly hydrophobic cholesteryl esters, trapping them inside the HDL core. |
| **[[Cholesteryl ester transfer protein]] (CETP)** | A plasma protein that facilitates the exchange of cholesteryl esters from HDL to [[Very low density Lipoprotein\|VLDL]] and [[Low Density Lipoprotein\|LDL]] in exchange for triacylglycerol. |
| **[[Scavenger receptor B1]] (SR-B1)** | A hepatic receptor that binds mature HDL and mediates the *selective uptake* of cholesteryl esters into the liver without degrading the entire HDL particle. |

#### Step-by-Step Mechanism of Reverse Cholesterol Transport

**1. Synthesis of Nascent HDL**
*   The liver and intestine synthesize and secrete lipid-poor, discoidal particles called **nascent HDL**. 
*   These particles consist primarily of a phospholipid bilayer, free cholesterol, and Apolipoprotein A-I.

**2. Cellular Cholesterol Efflux**
*   As nascent HDL circulates, it encounters peripheral cells, particularly lipid-laden [[macrophages]] (known as foam cells) located in arterial walls.
*   The membrane transporter **ABCA1** facilitates the active efflux of intracellular free cholesterol to the lipid-poor Apolipoprotein A-I, forming **pre-Î² HDL**.
*   Another transporter, **ABCG1**, interacts with more mature HDL particles to continue transferring cholesterol out of the cell.

**3. Cholesterol Esterification and HDL Maturation**
*   Once free cholesterol is loaded onto the HDL surface, the plasma enzyme **LCAT** (activated by Apolipoprotein A-I) takes action.
*   LCAT transfers a fatty acid from position 2 of [[phosphatidylcholine]] (lecithin) to the hydroxyl group of cholesterol, forming a cholesteryl ester.
*   Because cholesteryl esters are highly hydrophobic, they migrate into the core of the HDL particle. 
*   This core accumulation transforms the flat, discoidal nascent HDL into a spherical **[[High Density Lipoprotein|HDL3]]** particle, and eventually into a larger, cholesterol-rich **HDL2** particle.

**4. Transfer to Other Lipoproteins**
*   The HDL particle can hand off its cargo to other lipoproteins via **CETP**.
*   CETP swaps cholesteryl esters from HDL2 into VLDL, IDL, and LDL particles, taking triacylglycerol in return.
*   These apolipoprotein B-100-containing lipoproteins subsequently deliver the cholesterol back to the liver via LDL receptors.

**5. Hepatic Uptake and Excretion**
*   Mature HDL2 particles bind directly to **SR-B1** receptors on the surface of [[Bilirubin Metabolism|hepatocytes]].
*   The liver selectively extracts the cholesteryl esters from the HDL core. The lipid-depleted HDL particle (now HDL3) dissociates and re-enters the circulation to continue the cycle.
*   Inside the liver, cholesteryl esters are hydrolyzed back to free cholesterol. The liver then eliminates this cholesterol by excreting it directly into the [[bile]] or converting it into [[bile acids]]/[[bile salts]] for fecal excretion.

> [!warning] Diagram Alert
> flowchart of reverse cholesterol transport from peripheral tissues to the liver showing the roles of ABCA1, LCAT, CETP, and SR-B1

#### Mnemonic for the Reverse Cholesterol Transport Pathway

To remember the key players and sequence of Reverse Cholesterol Transport, remember: **"HALS Can Save"**
*   **H**DL (Starts the journey)
*   **A**BCA1 (Pumps cholesterol out of cells)
*   **L**CAT (Esterifies and traps the cholesterol)
*   **C**ETP (Transfers cargo to other lipoproteins)
*   **S**R-B1 (Delivers it safely into the liver)

#### Clinical Correlations & Disorders

*   **Tangier Disease (Familial Alpha-Lipoprotein Deficiency)**
    *   *Biochemical Defect:* Rare autosomal recessive mutation in the **ABCA1** transporter gene.
    *   *Pathogenesis:* Free cholesterol cannot exit peripheral cells to bind with Apolipoprotein A-I. Consequently, lipid-poor Apo A-I is rapidly degraded, leading to near-zero levels of circulating HDL. 
    *   *Clinical Presentation:* Massive accumulation of cholesteryl esters in the reticuloendothelial system, presenting pathognomonically as **enlarged, orange tonsils**, [[Chronic Liver Disease|hepatosplenomegaly]], and intermittent [[Inherited Peripheral Neuropathy\|peripheral neuropathy]].
*   **LCAT Deficiency**
    *   *Biochemical Defect:* Complete or partial lack of LCAT activity.
    *   *Pathogenesis:* Inability to esterify cholesterol results in the failure of nascent HDL to mature. Excess free cholesterol and phospholipids accumulate in plasma and tissues. 
    *   *Clinical Presentation:* Progressive corneal opacification, hemolytic anemia (due to altered RBC membrane lipids), and eventual [[Chronic renal failure|end-stage renal disease]]. A partial deficiency variant is known as **Fish-eye disease**.
*   **Atherosclerosis**
    *   *Pathogenesis:* When the capacity of RCT is overwhelmed or genetically impaired, excess cholesterol is trapped in subendothelial macrophages inside blood vessels, turning them into foam cells. This triggers [[inflammation]] and the formation of atheromatous plaques.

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
