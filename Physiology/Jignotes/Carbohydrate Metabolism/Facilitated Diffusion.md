---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 706
---

# Facilitated Diffusion

### Facilitated Diffusion in Carbohydrate Metabolism

Facilitated diffusion is a passive transport mechanism crucial for carbohydrate metabolism. Because [[glucose]] is a polar and hydrophilic molecule, it cannot freely cross the hydrophobic lipid bilayer of the [[cell membrane]]. Instead, it relies on specific carrier proteins to move down its concentration gradient without the expenditure of [[adenosine triphosphate]] (ATP).

#### Mechanism of Action
*   **Protein Family:** The [[glucose transporters]] (collectively known as GLUT proteins) are a family of closely related integral membrane proteins.
*   **Structure:** They span the cell membrane 12 times, with both their amino and carboxyl terminals located inside the [[cytoplasm]].
*   **Process:** Glucose binds to the extracellular face of the GLUT transporter, causing a conformational change in the protein that releases the glucose molecule into the intracellular space. 

> [!warning] Diagram Alert
> mechanism of facilitated diffusion of glucose across the cell membrane via glut transporters

#### Major Types of Glucose Transporters (GLUTs)
Different tissues express distinct isoforms of GLUT proteins to meet their specific metabolic requirements. 

| Transporter | Major Tissue Distribution | Primary Function / Characteristics |
| :--- | :--- | :--- |
| **[[Glucose Transporters\|GLUT-1]]** | Brain, [[kidney]] | Responsible for **basal glucose uptake**. High affinity ensures continuous glucose supply. |
| **GLUT-2** | Liver, kidney, intestine, beta cells of pancreas | Acts as the physiological **glucose sensor** in the pancreas. Bidirectional transport; low affinity but high capacity. |
| **GLUT-3** | Brain, kidney | Works alongside GLUT-1 for **basal glucose uptake** in highly glucose-dependent tissues. |
| **GLUT-4** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], adipose tissue | The *only* **insulin-stimulated glucose transporter**. Remains in intracellular vesicles until [[insulin]] triggers its insertion into the cell membrane. |
| **GLUT-5** | Jejunum, sperm | Primarily functions in **[[fructose]] transport** rather than glucose. |
| **GLUT-7** | [[Endoplasmic reticulum]] | Transports glucose 6-phosphate within the endoplasmic reticulum. |

> **Mnemonic for GLUT Transporters:**
> *   **GLUT 1 & 3**: **1** and **3** keep the **Brain** disease-free (Basal uptake for brain/kidneys).
> *   **GLUT 2**: **2**-way traffic in the **L**iver, **I**ntestine, **P**ancreas, and **K**idneys (LIPK).
> *   **GLUT 4**: **4** is for **F**it (skeletal muscle) and **F**at (adipose tissue)â€”needs **I**nsulin to open the door!
> *   **GLUT 5**: **F**ive is for **F**ructose.

#### Insulin Regulation of GLUT-4
In skeletal muscle and adipose tissue, glucose entry is tightly regulated by insulin.
1. In the resting (fasting) state, most GLUT-4 molecules reside in intracellular secretory vesicles.
2. When blood glucose rises, insulin is secreted and binds to the insulin receptor on the target cell.
3. This triggers an intracellular signaling cascade (involving PI3K and Akt protein kinase) that stimulates the rapid translocation of GLUT-4 vesicles to the cell membrane.
4. The insertion of GLUT-4 allows a rapid influx of glucose into the cell to lower blood glucose levels. 

> [!warning] Diagram Alert
> intracellular signaling cascade showing insulin binding to its receptor and the subsequent translocation of glut4 vesicles to the cell membrane

#### Contrast: Facilitated Diffusion vs. Secondary Active Transport
While most tissues utilize facilitated diffusion for glucose uptake, the absorption of glucose from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and the reabsorption of glucose from the kidney tubules require movement *against* a concentration gradient. 

*   **Sodium-dependent glucose cotransporters ([[SGLT]]):** These proteins (such as SGLT-1 in the intestine and SGLT-2 in the kidney) share no structural homology with the GLUT family. 
*   **Mechanism:** They use [[secondary active transport]], coupling the uphill transport of glucose with the downhill transport of sodium ions.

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
