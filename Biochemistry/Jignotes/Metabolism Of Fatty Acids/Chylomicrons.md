---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 353
---

# Chylomicrons

### Overview of Chylomicrons

Chylomicrons are the largest and least dense of the plasma [[lipoproteins]]. They are synthesized exclusively in the intestinal mucosal cells (enterocytes) and function primarily to transport exogenous lipids (dietary fats) from the gastrointestinal tract to peripheral tissues and the liver. 

> [!warning] Diagram Alert
> Assembly, secretion, and metabolic fate of chylomicrons showing the transition from nascent to mature forms and eventual hepatic clearance of remnants

### Structure and Composition

Because lipids are insoluble in water, they must be packaged into lipoproteins for transport in the aqueous environment of the blood. Chylomicrons have a highly hydrophobic core surrounded by a hydrophilic shell:
*   **Hydrophobic Core:** Contains predominantly triacylglycerol (85–90%) and a small amount of cholesteryl esters.
*   **Hydrophilic Shell:** Composed of a single layer of [[phospholipids]] (approximately 7-10%), unesterified [[cholesterol]], and specific protein molecules called [[apolipoproteins]] (1-2%).

#### Key Apolipoproteins in Chylomicrons
*   **Apolipoprotein B-48 (Apo B-48):** The major structural protein, unique to chylomicrons. It is synthesized in the rough endoplasmic reticulum of the intestinal mucosal cells and is absolutely essential for chylomicron assembly and secretion.
*   **Apolipoprotein C-II (Apo C-II):** Acquired later in the bloodstream; serves as an essential activator for the enzyme [[lipoprotein lipase]].
*   **Apolipoprotein E (Apo E):** Acquired in the bloodstream; acts as a critical ligand that is recognized by hepatic receptors for the clearance of chylomicron remnants by the liver.

> **Mnemonic:** To remember the apolipoproteins associated with chylomicrons, think **"B-C-E"**: **B**ig **C**hylomicrons **E**nter the bloodstream! (**B**-48, **C**-II, **E**).

### Synthesis and Secretion

The formation of chylomicrons involves several highly coordinated intracellular steps within the intestinal mucosal cells:
1.  **Digestion and Absorption:** Dietary [[triacylglycerols]] are broken down into [[free fatty acids]] and 2-monoacylglycerol by digestive enzymes and absorbed by enterocytes.
2.  **Re-esterification:** Inside the enterocytes, these components are re-esterified to form endogenous triacylglycerol and cholesteryl esters in the smooth endoplasmic reticulum.
3.  **Assembly:** The newly formed lipids are packaged with Apolipoprotein B-48. This process requires the microsomal triglyceride transfer protein (MTP), which loads the lipids onto the growing Apo B-48 molecule.
4.  **Secretion:** The assembled particles, known as **nascent chylomicrons**, are secreted via reverse pinocytosis into the lacteals (intestinal lymphatic vessels). 
5.  **Entry into Circulation:** From the lymphatic system, they travel through the thoracic duct and empty directly into the systemic circulation via the left subclavian vein.

### Maturation in the Bloodstream

When chylomicrons first enter the bloodstream, they are "nascent" (functionally incomplete). 
*   In the plasma, nascent chylomicrons rapidly interact with circulating High-density lipoprotein (HDL) particles.
*   High-density lipoprotein transfers Apolipoprotein C-II and Apolipoprotein E to the nascent particle, converting it into a **mature chylomicron**.

### Metabolism and Peripheral Tissue Utilization

The primary function of mature chylomicrons is the delivery of dietary triacylglycerol to peripheral tissues, particularly adipose tissue, [[cardiac muscle]], and skeletal muscle.

1.  **Activation of Lipoprotein Lipase (LPL):** Apolipoprotein C-II on the surface of the mature chylomicron activates lipoprotein lipase, an enzyme anchored to the capillary endothelium of peripheral tissues.
2.  **Hydrolysis of Triacylglycerol:** lipoprotein lipase catalyzes the hydrolysis of the chylomicron's triacylglycerol core, yielding free fatty acids and [[glycerol]].
3.  **Uptake by Tissues:** 
    *   The free fatty acids are taken up by muscle cells for energy oxidation or by adipose tissue for re-esterification and storage.
    *   The glycerol is released into the blood and taken up by the liver, where it is used for [[glycolysis]] or [[gluconeogenesis]].

### Formation and Clearance of Chylomicron Remnants

As >90% of the triacylglycerol core is depleted, the chylomicron progressively shrinks in size and increases in density.
*   The particle returns its Apolipoprotein C-II back to High-density lipoprotein but retains Apolipoprotein E and Apolipoprotein B-48. 
*   This depleted, smaller particle is now called a chylomicron remnant.
*   **Hepatic Clearance:** The chylomicron remnant travels to the liver, where Apolipoprotein E binds to specific hepatic receptors (such as the [[High Density Lipoprotein|LDL receptor]] and LDL receptor-related protein). The remnant is subsequently internalized via [[receptor-mediated endocytosis]] and degraded by lysosomal enzymes, delivering dietary cholesterol to the liver.

### Clinical Significance and Associated Disorders

| Disorder | Biochemical Defect | Clinical and Laboratory Findings |
| :--- | :--- | :--- |
| **Familial Chylomicronemia Syndrome** (Type I Hyperlipoproteinemia) | Inherited deficiency of lipoprotein lipase or its coenzyme, Apolipoprotein C-II. | Massive accumulation of chylomicrons in fasting plasma, creating a "milky" appearance. Presents with eruptive xanthomas, recurrent [[Acute Pancreatitis\|pancreatitis]], and [[Chronic Liver Disease\|hepatosplenomegaly]]. |
| **[[Abetalipoproteinemia]]** | Mutation in the microsomal triglyceride transfer protein (MTP) gene, leading to absent Apolipoprotein B-48 and B-100 synthesis. | Complete absence of chylomicrons, VLDL, and LDL. Presents with severe fat malabsorption (steatorrhea), acanthocytosis, and profound deficiency of [[Vitamins (Fat Soluble - A, D, E, K)\|fat-soluble vitamins]] (A, D, E, K) leading to neurologic and retinal damage. |
| **Familial Dysbetalipoproteinemia** (Type III Hyperlipoproteinemia) | Abnormal/defective Apolipoprotein E. | Inability of the liver to clear chylomicron remnants and IDL. Results in elevated blood cholesterol and triglycerides, and is highly associated with premature [[atherosclerosis]]. |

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
