---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 725
---

# Lipid Transport Physiology

### Composition of Lipoproteins
[[Lipids]] are transported in the [[Blood|blood plasma]] packaged inside spherical complexes known as [[lipoproteins]]. The structure of a lipoprotein consists of two main regions:
*   **Hydrophobic Core**: Contains highly insoluble [[triglycerides]] and cholesteryl esters.
*   **Outer Polar Layer**: Composed of [[phospholipids]], free [[cholesterol]], and specific apoproteins that stabilize the particle and direct its metabolism.

### Classes of Lipoproteins
Lipoproteins are classified based on their density, size, and the specific apoproteins they carry. Listed in decreasing order of their atherogenicity (potential to promote [[atherosclerosis]]), the clinically important lipoproteins are:
1.  **[[Low Density Lipoprotein\|Low-density lipoprotein]] ([[Low Density Lipoprotein|LDL]])**: The most atherogenic particle, responsible for delivering cholesterol to [[Ketolysis\|extrahepatic tissues]]. 
2.  **Very-low-density lipoprotein ([[Very low density Lipoprotein|VLDL]])**: Secreted by the liver, these are large, triglyceride-rich particles containing the structural protein apoB-100.
3.  **[[Chylomicrons]]**: The largest lipoproteins (diameter 100-1000 nm), synthesized in the [[intestinal mucosa]] to transport dietary lipids. They specifically contain apoB-48.
4.  **High-density lipoprotein ([[High Density Lipoprotein|HDL]])**: The least atherogenic (and highly protective) particle, involved in [[reverse cholesterol transport]].

> **Mnemonic for Atherogenicity:**
> **L**ittle **V**illains **C**ause **H**arm
> **L**DL > **V**LDL > **C**hylomicrons > **H**DL

### Pathways of Lipid Transport

> [!warning] Diagram Alert
> flowchart showing the exogenous and endogenous pathways of lipoprotein metabolism, illustrating the liver, intestine, peripheral tissues, and the transformation of chylomicrons and VLDL into their remnants and LDL

#### 1. Exogenous Pathway (Dietary Lipid Transport)
This pathway is responsible for transporting dietary triglycerides and cholesterol from the gut to the rest of the body.
*   Dietary lipids absorbed from the ileum are packaged into chylomicrons inside the intestinal mucosa.
*   These chylomicrons travel through the lymphatic system and enter the bloodstream.
*   In the capillaries of skeletal muscle and adipose tissue, the enzyme extracellular [[lipoprotein lipase]] (activated by apolipoprotein CII) hydrolyzes the triglycerides stored in the chylomicrons.
*   The tissues take up the resulting [[free fatty acids]] and [[glycerol]] for energy or storage.
*   The remaining chylomicron remnants, which retain their full complement of cholesteryl esters, circulate to the liver.
*   These remnants bind to specific receptors on [[Bilirubin Metabolism|hepatocytes]] and are cleared from the plasma via [[endocytosis]]. 
*   Once inside the liver, the liberated cholesterol can be stored, oxidized into [[bile acids]], secreted unaltered into the [[bile]], or incorporated into the endogenous pathway.

#### 2. Endogenous Pathway (Hepatic Lipid Transport)
This pathway distributes lipids synthesized or processed by the liver to peripheral tissues.
*   The liver secretes triglyceride-rich VLDL particles into the circulation.
*   Similar to the exogenous pathway, extracellular lipoprotein lipase degrades the triglycerides in VLDL.
*   As triglycerides are removed, VLDL is converted into [[Intermediate-Density Lipoproteins\|intermediate-density lipoprotein]] (IDL) and subsequently into cholesterol-rich LDL.
*   The LDL particles bind to specific LDL receptors located on extrahepatic tissues and the liver, where they are internalized via endocytosis to deliver cholesterol.

#### 3. Reverse Cholesterol Transport
While details are less heavily emphasized, this pathway involves HDL particles gathering excess cholesterol from peripheral tissues and returning it to the liver for excretion, serving a protective cardiovascular function. 

### Clinical Correlates & Targets for Therapy

Evaluating a patient's [[Lipid Metabolism And Transport|lipid profile]] is essential to determine the risk for atherosclerotic cardiovascular disease and the need for antihyperlipidemic drug therapy. 

**Table: Normal Lipid Profile Categories**

| Lipid Component | Optimal / Normal Level | Borderline High | High / Very High |
| :--- | :--- | :--- | :--- |
| **Total Cholesterol** | <200 mg/dL | 200-239 mg/dL | >240 mg/dL |
| **LDL-C** | <100 mg/dL (optimal) / 100-129 mg/dL (normal) | 130-159 mg/dL | 160-189 mg/dL (High) / >190 mg/dL (Very High) |
| **Triglycerides** | <150 mg/dL | 150-199 mg/dL | 200-499 mg/dL (High) / >500 mg/dL (Very High) |
| **[[High Density Lipoprotein\|HDL-C]]** | >60 mg/dL | 40-60 mg/dL | <40 mg/dL (Low, constitutes high risk) |

**Genetic Hyperlipidemias**
Defects in specific enzymes or receptors in the lipid transport pathways result in varying phenotypes of hyperlipidemias:
*   **Type I Hyperlipidemia**: Characterized by a deficiency of lipoprotein lipase or an absence of normal apolipoprotein CII. This results in vastly elevated plasma levels of chylomicrons. Notably, this specific type is *not* associated with an increase in coronary heart disease. 
*   *Treatment for Type I*: Managed with a strict low-fat diet, as no drug therapy is effective for lowering the plasma lipoprotein levels in this specific condition.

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
