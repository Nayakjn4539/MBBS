---
status: pending
tags: []
subject: Physiology
topic: Endocrine Pancreas
up: 916
---

# Islets of Langerhans

### Endocrine Pancreas and Islets of Langerhans

The endocrine pancreas plays a crucial role in controlling the digestion, storage, and utilization of nutrients. While the [[exocrine pancreas]] constitutes about 80% of the total pancreatic tissue, the endocrine pancreas makes up only 1-2% of the gland's mass but is vital for energy metabolism and glucose homeostasis.

#### Structural and Functional Anatomy
*   **Discovery:** Described by the German medical student Paul Langerhans in 1869.
*   **Quantity and Distribution:** There are approximately 1 million islets in the human [[pancreas]]. They are more abundant in the tail of the pancreas compared to the head and body.
*   **Morphology:** Oval-shaped clusters of cells with a diameter ranging from 50 to 300 Âµm. Each islet contains about 2,500 cells.

> [!warning] Diagram Alert
> Histological structure of an Islet of Langerhans showing the central distribution of Beta cells and peripheral distribution of Alpha and Delta cells within the pancreatic acini

#### Cellular Composition of Islets of Langerhans
The islets consist of four major hormone-secreting cell types, distinguished by their morphological and staining characteristics.

| Cell Type | Alternative Name | Abundance | Location within Islet | Major Secretions |
| :--- | :--- | :--- | :--- | :--- |
| **$\beta$ cells** | B cells | 70-80% | Central | [[Insulin]], [[Proinsulin]], Amylin, [[C-Peptide]], Pancreostatin |
| **$\alpha$ cells** | A cells | 20-25% | Peripheral / Outer rim | [[Glucagon]] |
| **$\delta$ cells** | D cells | ~5% | Scattered | [[Somatostatin]] |
| **F cells** | PP cells | 1-2% | Randomly distributed | [[Pancreatic polypeptide]] |

*Note: The proportion of $\alpha$ cells and F cells can vary by region. Islets in the posterior part of the head of the pancreas (arising from the ventral pancreatic bud) have a relatively large number of F cells and few $\alpha$ cells.*

#### Hormones of the Endocrine Pancreas
*   **Insulin**: The primary anabolic, antidiabetogenic, and antiketogenic hormone of the body. Secreted by $\beta$ cells, it promotes the storage of nutrients (glycogenesis, lipogenesis, protein synthesis). $\beta$ cells actually inhibit their own secretion through the release of Pancreostatin.
*   **Glucagon**: A catabolic hormone secreted by $\alpha$ cells with metabolic actions opposite to those of insulin. It promotes nutrient mobilization (glycogenolysis, gluconeogenesis, lipolysis).
*   **Somatostatin**: Secreted by $\delta$ cells, it acts primarily in a paracrine fashion to inhibit the secretion of both insulin and glucagon, as well as pancreatic polypeptide. 
*   **Pancreatic Polypeptide**: Secreted by [[F cells]], its exact physiological role is less defined, but it is known to be elevated in islet cell tumors and influenced by cholinergic innervation.

#### Blood Supply and Fate of Islet Hormones
*   **High Vascularity:** Despite making up only 1-2% of the pancreatic mass, the Islets of Langerhans receive about 10% of the total pancreatic blood supply.
*   **Portal Venous Drainage:** Hormones secreted from the islets are released into the pancreatic vein, which drains directly into the portal vein and then to the liver. 
*   **Hepatic First-Pass Effect:** Because of this portal drainage, the liver gets the first and maximum exposure to the highest concentrations of insulin and glucagon before these hormones enter the general systemic circulation. This is critical since the liver is the primary site of substrate metabolism.
*   **Intra-islet Portal System:** A specialized portal arrangement of blood vessels within the pancreas allows hormones secreted from one cell group to directly reach and influence other islet cells (paracrine communication).

#### Innervation of the Islets of Langerhans
The islets are richly innervated by both divisions of the [[autonomic nervous system]], which integrate with nutrient-sensing centers in the Adrenal Gland and brain stem.
*   **Parasympathetic stimulation**: Vagal nerve endings release [[acetylcholine]], which acts on **M3 muscarinic receptors** to *increase* insulin secretion during hyperglycemic or feeding conditions.
*   **Sympathetic stimulation**: Sympathetic nerves release [[norepinephrine]]. 
    *   Activation of **$\alpha$2-adrenergic receptors** *inhibits* insulin secretion (dominant effect during hypoglycemia or stress).
    *   Activation of **$\beta$2-adrenergic receptors** can stimulate insulin secretion (seen if $\alpha$-receptors are pharmacologically blocked).
    *   Sympathetic stimulation strongly *increases* glucagon secretion.

#### Paracrine Regulation within the Islet
The close proximity of the different cell types allows for local (paracrine) feedback mechanisms:
1.  **Glucagon** stimulates the secretion of insulin and somatostatin.
2.  **Insulin** inhibits the secretion of glucagon.
3.  **Somatostatin** inhibits the secretion of both insulin and glucagon.

> **Mnemonic for Islet Cell Types and Secretions:**
> **B**ad **A**pples **D**ont **F**all 
> **B**eta = Insulin
> **A**lpha = Glucagon
> **D**elta = Somatostatin
> **F**-cell = Pancreatic Polypeptide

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
