---
status: pending
tags: []
subject: Biochemistry
topic: Compound Lipids
up: 461
---

# Plasmalogens

### Structure and Chemistry of Plasmalogens

Plasmalogens are a unique subclass of [[glycerophospholipids]], which belong to the broader category of compound lipids. They are characterized by a specific variation in their molecular backbone, making them distinct from standard [[phospholipids]]. 

*   **Ether Linkage:** The defining feature of a plasmalogen is that the fatty acid at the C1 position of [[glycerol]] is replaced by an aliphatic long-chain unsaturated alcohol. This is attached via an ether linkage rather than a traditional ester linkage.
*   **Vinyl Ether Bond:** The alkyl group at the C1 position contains an $\alpha$-$\beta$ unsaturated double bond, forming a vinyl ether aldehydogenic linkage (-CH2-O-CH=CH-R').
*   **C2 and C3 Positions:** The second hydroxyl group (C2) of glycerol is esterified to a standard fatty acid. The third carbon (C3) is linked to a phosphate group and a nitrogenous base.
*   **Nomenclature:** To distinguish them from standard glycerophospholipids, plasmalogens use the suffix **"-al"** instead of "-yl" (e.g., phosphatidalethanolamine instead of [[phosphatidylethanolamine]]).

> [!warning] Diagram Alert
> Structure of a typical plasmalogen showing the glycerol backbone, the ether-linked unsaturated alkyl chain at C1, the ester-linked fatty acid at C2, and the phosphate-nitrogenous base at C3

### Major Types and Tissue Distribution

Plasmalogens make up approximately 10% of the total phospholipids in the brain, nervous tissue, muscle, and [[mitochondria]]. 

1.  **Phosphatidalethanolamine:** Contains ethanolamine as the nitrogenous base. It is the most abundant plasmalogen in [[Signal Transmission in Myelinated Fibers\|myelin]] and nerve tissue.
2.  **Phosphatidalcholine:** Contains choline as the nitrogenous base and is found abundantly in [[cardiac muscle]].
3.  **Phosphatidalserine:** Contains [[serine]] as the nitrogenous base.

### Biological Functions

*   **Membrane Structural Integrity:** They act as essential structural components of biomembranes in the [[central nervous system]] and muscle tissues.
*   **Antioxidant Role:** The vinyl ether bond is highly susceptible to oxidative cleavage. Consequently, plasmalogens have a protective effect against [[reactive oxygen species]] (ROS) and serve as endogenous antioxidants that protect cell membranes from free radical damage.
*   **Platelet Aggregation:** They are closely related to platelet-activating factor (PAF), another ether lipid involved in [[Platelets|platelet aggregation]] and degranulation. 

### Biosynthesis of Plasmalogens

The synthesis of plasmalogens is a complex pathway that begins in the [[peroxisomes]] and is completed in the [[endoplasmic reticulum]].

1.  **Initiation:** The pathway starts with dihydroxyacetone phosphate (DHAP), an intermediate of [[glycolysis]].
2.  **Peroxisomal Stage:** The critical enzyme alkyldihydroxyacetone-phosphate synthase catalyzes the exchange of the 1-O-acyl group of acyldihydroxyacetone phosphate with a long-chain fatty alcohol. This essential step occurs exclusively in the peroxisomes.
3.  **Maturation:** Subsequent steps include the transfer of a long-chain fatty acid to the C2 position and the addition of the nitrogenous base (from CDP-choline or CDP-ethanolamine).
4.  **Desaturation:** The final step is the action of a [[desaturase]] enzyme on the alkyl residue at the 1st carbon atom, utilizing molecular oxygen and [[NADPH]] to create the characteristic double bond.

### Chemical Hydrolysis and Laboratory Testing

When subjected to hydrolysis, plasmalogens yield specific components due to their unique ether bond:
*   One molecule of a long-chain aliphatic aldehyde.
*   One fatty acid.
*   One glycerol-3-phosphate.
*   One nitrogenous base (usually ethanolamine or choline).

**Schiff's Reagent Test:** When the unsaturated ether group at the C1 position is hydrolyzed, it yields a saturated aldehyde (like palmitic aldehyde or stearic aldehyde). This gives a positive reaction (pink/magenta color) when tested with Schiff's reagent after pretreatment of the phospholipid with mercuric chloride.

### Comparison: Standard Phospholipids vs. Plasmalogens

| Feature | Standard Glycerophospholipids | Plasmalogens |
| :--- | :--- | :--- |
| **C1 Linkage** | Ester linkage | Vinyl ether linkage |
| **C1 Substituent** | Fatty acid | Unsaturated aliphatic long-chain alcohol |
| **Nomenclature** | Suffix "-yl" (e.g., Phosphatidylcholine) | Suffix "-al" (e.g., Phosphatidalcholine) |
| **Abundance** | Ubiquitous in all cell membranes | Highly concentrated in myelin, brain, and [[heart]] |

### Clinical Correlations

#### Zellweger Syndrome (Cerebrohepatorenal Syndrome)
*   **Pathology:** A severe genetic disorder characterized by the absence or reduction of functional peroxisomes. 
*   **Biochemical Defect:** Because the initial key enzyme (alkyldihydroxyacetone-phosphate synthase) required for plasmalogen synthesis is located in the peroxisomes, patients with Zellweger syndrome cannot synthesize adequate amounts of plasmalogens.
*   **Clinical Presentation:** Results in severe neurological deficits, profound [[Somatotropes|intellectual disability]], and early death, underscoring the critical role of plasmalogens in nervous system development.

> **Mnemonic:** 
> **P**eroxisomes **P**roduce **P**lasmalogens. 
> **Z**ero Peroxisomes in **Z**ellweger = Zero Plasmalogens!

#### Multiple Sclerosis
*   **Pathology:** A chronic demyelinating disease of the central nervous system.
*   **Biochemical Findings:** There is a significant loss of phospholipids from the white matter of the brain and spinal cord, particularly a marked depletion of ethanolamine plasmalogen. This loss causes the lipid composition of the white matter to pathologically resemble that of gray matter.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
