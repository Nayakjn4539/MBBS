---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 705
---

# Glucose Transport

### Mechanisms of Glucose Transport

The transport of [[glucose]] across the [[cell membrane]] is essential for cellular energy production and carbohydrate metabolism. Because glucose is a large, polar, hydrophilic molecule, it cannot simply diffuse across the lipid bilayer. Instead, it utilizes two primary transport mechanisms: **[[facilitated diffusion]]** (via GLUT transporters) and **[[secondary active transport]]** (via SGLT transporters). 

#### 1. Facilitated Diffusion (GLUT Transporters)
Facilitated diffusion is a passive process that moves glucose *down* its concentration gradient without the direct expenditure of [[Adenosine Triphosphate|ATP]]. This process is mediated by a family of carrier proteins known as **[[Glucose Transporters]] (GLUTs)**, which typically span the cell membrane 12 times. 

| Transporter Type | Primary Tissue Localization | Functional Characteristics & Notes |
| :--- | :--- | :--- |
| **[[Glucose Transporters\|GLUT1]]** | Brain, [[kidney]], red blood cells (RBCs), placenta | Responsible for **basal glucose uptake**. Has a high affinity for glucose to ensure constant energy supply. |
| **GLUT2** | Liver, kidney, intestine, beta cells of pancreas | Has a low affinity (high Km) but high capacity. Acts as a **glucose sensor** in beta cells to regulate insulin secretion. Allows bidirectional transport (e.g., glucose exit from the liver during [[gluconeogenesis]]). |
| **GLUT3** | Brain, kidney, placenta | Works with GLUT1 for **basal glucose uptake**, highly critical for neurons which require a constant, insulin-independent glucose supply. |
| **GLUT4** | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]], [[cardiac muscle]], adipose tissue | **[[Insulin]]-dependent**. Resides in intracellular vesicles and translocates to the cell membrane only when stimulated by insulin or exercise. |
| **GLUT5** | Jejunum, sperm | Specialized for the transport of **[[fructose]]** rather than glucose. |
| **GLUT7** | [[Endoplasmic reticulum]] | Transports **glucose-6-phosphate** across the endoplasmic reticulum membrane (crucial for liver releasing free glucose). |

*Mnemonic to remember the major GLUTs:*
*   **GLUT 1** & **3**: **1**n **3**r (In the brain/neurons & RBCs)
*   **GLUT 2**: **B**eta cells, **I**ntestine, **L**iver, **K**idney (**BILK**)
*   **GLUT 4**: **4** limbs (skeletal muscle) & **4** fat (adipose tissue)
*   **GLUT 5**: **F**ive = **F**ructose!

#### 2. Secondary Active Transport (SGLT Transporters)
Secondary active transport moves glucose *against* its concentration gradient by coupling its transport with the inward, downhill movement of sodium ions (Na+). The Na+ gradient is actively maintained by the Na+/K+ ATPase pump on the basolateral membrane. This transport is mediated by **Sodium-Glucose Cotransporters (SGLTs)**.

| Transporter Type | Primary Tissue Localization | Functional Characteristics & Notes |
| :--- | :--- | :--- |
| **SGLT1** | [[Parts of GI System\|Small intestine]], late [[proximal convoluted tubule]] (kidney) | High-affinity, low-capacity. Transports 1 glucose molecule coupled with 2 Na+ ions. Captures the remaining trace amounts of glucose. |
| **SGLT2** | Early proximal convoluted tubule (kidney) | Low-affinity, high-capacity. Transports 1 glucose molecule coupled with 1 Na+ ion. Responsible for the reabsorption of ~90% of filtered glucose. Blocked by SGLT2 inhibitors (e.g., gliflozins) to treat [[diabetes mellitus]]. |

> [!warning] Diagram Alert
> Flowchart illustrating the coupled action of SGLT on the apical membrane and GLUT2 on the basolateral membrane for intestinal and renal glucose absorption

### Role of Insulin in Glucose Transport

The necessity of insulin for glucose uptake divides the body's tissues into two distinct categories:

**1. Insulin-Dependent Glucose Uptake**
*   **Tissues:** Skeletal muscle, cardiac muscle, and adipose tissue.
*   **Mechanism:** In the resting state, GLUT4 proteins are sequestered in intracellular vesicles. When insulin binds to the insulin receptor (a tyrosine kinase receptor), it triggers a signaling cascade (via IRS proteins and PI3K/Akt pathway). This signaling induces the rapid exocytosis and insertion of GLUT4 vesicles into the [[plasma membrane]], allowing massive glucose influx to lower [[Blood glucose homeostasis|blood glucose levels]]. 
*   **Exercise effect:** Muscular contraction can also trigger GLUT4 translocation to the membrane independently of insulin via AMPK activation, providing working muscles with required energy.

> [!warning] Diagram Alert
> Cellular mechanism showing insulin binding to its receptor, subsequent PI3K/Akt signaling, and the translocation of GLUT4 storage vesicles to the cell membrane

**2. Insulin-Independent Glucose Uptake**
*   **Tissues:** Brain (neurons), liver (hepatocytes), red blood cells, kidney, and [[intestinal mucosa]].
*   **Mechanism:** These cells rely on GLUT1, GLUT2, and GLUT3, which are constitutively expressed on the cell membrane at all times. 
*   *Clinical Correlation:* During diabetes mellitus (insulin deficiency), glucose cannot easily enter muscles and fat but freely floods insulin-independent tissues. The resultant intracellular hyperglycemia in these tissues causes glucotoxicity, leading to diabetic complications like [[Demyelinating Neuropathies\|neuropathy]], [[Diabetic Nephropathy\|nephropathy]], and retinopathy (via the accumulation of sorbitol and advanced glycosylation end products).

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
