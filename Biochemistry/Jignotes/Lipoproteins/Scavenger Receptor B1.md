---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 408
---
# Scavenger Receptor B1

### Scavenger Receptor B1 (SR-B1)

**Scavenger Receptor B1 (SR-B1)** is a specialized cell surface receptor belonging to the Class B scavenger receptors. It is primarily recognized as the major **[[High Density Lipoprotein\|HDL receptor]]** and plays a pivotal role in lipoprotein metabolism, specifically governing the movement of [[cholesterol]] into and out of High-Density Lipoprotein ([[High Density Lipoprotein|HDL]]) particles.

#### Key Characteristics and Ligand Recognition
*   **Ligand:** The primary ligand for SR-B1 is **[[Apolipoproteins|Apolipoprotein A-I]] (Apo A-I)**, which is the major structural apolipoprotein found on the surface of HDL particles.
*   **Receptor Type:** Unlike the LDL receptor, which engulfs the entire lipoprotein particle via [[receptor-mediated endocytosis]], SR-B1 operates via a unique non-endocytotic mechanism. 

> [!warning] Diagram Alert
> mechanism of selective uptake of cholesteryl esters by SR-B1 compared to receptor-mediated endocytosis of LDL

#### Mechanism of Action: Selective Uptake
The defining feature of SR-B1 is its ability to perform **selective uptake**.
1.  The HDL particle binds to SR-B1 on the [[cell membrane]] via Apo A-I.
2.  The receptor facilitates the extraction and transfer of cholesteryl esters and free cholesterol from the hydrophobic core of the HDL directly into the cell.
3.  The lipid-depleted, smaller HDL particle is *not* internalized. Instead, it disassociates from the receptor and is released back into the bloodstream to scavenge more cholesterol.

#### Dual Role in Lipid Metabolism
SR-B1 demonstrates a bidirectional, dual role depending on the specific tissue in which it is expressed:

| Tissue Location | Primary Function of SR-B1 | Purpose |
| :--- | :--- | :--- |
| **Liver (Hepatocytes)** | Mediates **selective uptake** of cholesteryl esters *from* HDL into the cell. | Provides cholesterol for excretion via bile acid synthesis. |
| **Steroidogenic tissues** (e.g., [[Adrenal Glands - Anatomy and Physiology\|Adrenal glands]], [[Ovaries]], Testes) | Mediates **selective uptake** of cholesterol *from* HDL into the cell. | Provides essential [[Lipids\|lipid]] precursors required for steroid hormone synthesis. |
| **Peripheral tissues** (e.g., [[Macrophages]]) | Facilitates **cholesterol efflux** *out* of the cell and onto the HDL particles. | Clears excess cellular cholesterol to prevent [[Folate#Toxicity\|toxicity]] and foam cell formation. |

#### Role in Reverse Cholesterol Transport (RCT)
SR-B1 is the critical terminal gateway for **[[Reverse cholesterol transport]]**, the pathway by which excess cholesterol is safely cleared from the body:
1.  **Efflux:** Excess cholesterol from peripheral tissues (like macrophages in arterial walls) is loaded onto nascent HDL via transporters (like ABCA1 and SR-B1).
2.  **Esterification:** The cholesterol is esterified by [[Lecithin-cholesterol acyltransferase]] (LCAT) to form mature, spherical HDL.
3.  **Delivery to Liver:** Mature HDL travels to the liver, where it binds to hepatic **SR-B1**.
4.  **Excretion:** SR-B1 selectively offloads the cholesteryl esters into the hepatocytes, where it is converted into [[bile acids]] or directly excreted into the [[bile]]. 

#### Clinical Significance
*   **[[Atherosclerosis]] Protection:** By driving reverse cholesterol transport and mediating the removal of cholesterol from the bloodstream and peripheral tissues, properly functioning SR-B1 offers strong protection against atherosclerosis and coronary heart disease.
*   **Diagnostic Value:** Defective SR-B1 function or mutations can impair HDL clearance, leading to abnormally high but dysfunctional HDL levels, concurrently increasing cardiovascular risk. 

> **Mnemonic for SR-B1 Functions:**
> **S**electively **R**eceives **B**ile precursors & **1** (Steroid) hormones! 
> *(Reminds you that SR-B1 is responsible for **Selective** uptake into the liver for **Bile** and into glands for **Steroids**)*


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
