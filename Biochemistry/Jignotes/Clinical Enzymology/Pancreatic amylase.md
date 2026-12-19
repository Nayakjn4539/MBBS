---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 144
---

### Pancreatic Amylase

Pancreatic amylase (also known as amylopsin) is a crucial digestive [[Enzyme|enzyme]] belonging to the class of hydrolases. It plays a major role in [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]] by catalyzing the breakdown of complex dietary carbohydrates into simpler absorbable sugars in the small intestine. 

#### Basic Properties and Mechanism of Action
*   **Enzyme Type:** It is an endoglycosidase and an $\alpha$-amylase.
*   **Substrates:** Cleaves the internal $\alpha-1,4$ glycosidic linkages in [[starch]], [[glycogen]], and related polysaccharides.
*   **Products:** Produces [[maltose]], maltotriose, and branched oligosaccharides known as limit dextrins.
*   **Activators:** Requires calcium ions and chloride ions for optimal catalytic activity.
*   **Optimum pH:** 7.1 (requires the highly acidic gastric juice to be neutralized by bicarbonate-rich [[pancreatic juice]] for optimal function).

> [!warning] Diagram Alert
> Flowchart demonstrating the breakdown of dietary starch into maltose and limit dextrins by pancreatic amylase

#### Isoenzymes of Amylase
Amylase exists in two major isoenzymes which can be differentiated in the laboratory to pinpoint the source of elevation:
1.  **P-type (Pancreatic isoenzyme):** Synthesized exclusively by the pancreatic acinar cells.
2.  **S-type (Salivary isoenzyme):** Synthesized by the [[salivary glands]].

*Clinical Testing Note:* The two isoenzymes can be distinguished using an inhibition test. A protein inhibitor extracted from wheat selectively inhibits the S-type isoenzyme, allowing for the specific measurement of pancreatic activity.

#### Clinical Enzymology and Diagnostic Importance
Serum amylase and urine amylase are heavily utilized biomarkers in clinical practice, primarily for the diagnosis of [[acute pancreatitis]].

##### Normal Reference Values
| Specimen | Normal Range |
| :--- | :--- |
| **Serum** | 50-120 IU/L (or 80-180 Somogyi units/dL) |
| **Urine** | < 375 U/L (or 250-850 Somogyi units/24 hours) |

##### Acute Pancreatitis
In acute pancreatitis, premature activation of zymogens causes autodigestion of the [[pancreas]], leading to massive release of pancreatic amylase into the bloodstream.
*   **Timeline in Serum:** Activity begins to rise within **5 to 12 hours** of symptom onset, reaches peak levels (often $>1000$ IU/L) within **12 to 24 hours**, and returns to normal within **2 to 4 days** as the acute phase subsides.
*   **Timeline in Urine:** [[Pancreatic amylase|Amylase]] is a relatively small molecule and is rapidly cleared by the kidneys. Urine amylase rises on the first day and notably remains elevated for **7 to 10 days**. Therefore, urine amylase is a superior marker for patients who present to the clinic a few days after the onset of pain.

##### Other Causes of Hyperamylasemia
While values above 1000 IU/L almost always indicate acute pancreatitis, mild to moderate elevations (<500 IU/L) can be seen in several other intra-abdominal or salivary pathologies.

**Mnemonic to remember causes of elevated Amylase: "PAMPAS"**
*   **P** - Pancreatitis (Acute and Chronic) / [[Peptic Ulcer Disease\|Peptic ulcer]] (Perforated)
*   **A** - Abdominal catastrophes (e.g., [[Intestinal Obstruction in neonate|intestinal obstruction]], mesenteric ischemia)
*   **M** - [[Mumps]] / [[Pancreatic amylase#Macroamylasemia|Macroamylasemia]]
*   **P** - Parotitis (Inflammation of the parotid gland)
*   **A** - Alcoholism / Biliary tract disease
*   **S** - Salivary duct stones / [[Cholelithiasis|Gallstones]]

#### Diagnostic Ratios and Special Conditions

##### Amylase-Creatinine Clearance Ratio (ACCR)
To differentiate acute pancreatitis from other causes of hyperamylasemia, the clearance ratio of amylase to [[Routine urine analysis|creatinine]] is calculated.
*   **Formula:** $ACCR = \frac{Urine\ amylase}{Serum\ amylase} \times \frac{Serum\ creatinine}{Urine\ creatinine} \times 100$
*   **Interpretation:**
    *   **Normal:** 1.0% - 4.4%
    *   **Acute pancreatitis:** 7% - 15% (Renal clearance of amylase is significantly increased due to altered tubular reabsorption).

##### Macroamylasemia
A benign condition characterized by a persistent elevation of serum amylase with no apparent clinical symptoms of pancreatic disease.
*   **Pathophysiology:** Amylase complexes with circulating [[immunoglobulins]] (typically IgG or IgA), forming a high-molecular-weight macromolecule. 
*   **Diagnosis:** Because the macro-complex is too large to pass through the [[Role of capillary endothelium, basement membrane, and podocytes#Glomerular Filtration Barrier|glomerular filtration barrier]], **serum amylase is high** but **urine amylase is normal or low**.

#### Laboratory Assay Methods
Commonly used methods for quantifying amylase activity include:
1.  **Amyloclastic method:** A rapid diagnostic test measuring the disappearance of the starch substrate. Starch forms a blue complex with iodine; as pancreatic amylase breaks it down, the decrease in blue color is measured spectrophotometrically.
2.  **Saccharogenic method (Somogyi method):** A highly accurate method that measures the appearance of the product (reducing sugars like maltose).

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
