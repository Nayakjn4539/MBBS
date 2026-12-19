---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 23
Date: 2026-09-05
Time: 23:05
video link:
---
# Mechanisms of Cell Injury

The functional and morphologic consequences of cell injury depend on the type, state, and adaptability of the injured cell, as well as the nature, severity, and duration of the injurious stimulus . The pathogenesis of cell injury involves a complex interplay of biochemical and molecular changes that disrupt essential cellular functions.

The principal intracellular targets of injurious stimuli are [[mitochondria]], [[Cell Membrane|cell membranes]], the machinery of protein synthesis, and [[DNA]] .

#### 1. ATP Depletion and Mitochondrial Damage

Mitochondria act as the arbiters of life and death for cells because they supply life-sustaining energy in the form of [[Adenosine Triphosphate]] (ATP) and are highly sensitive to various injurious stimuli, including [[hypoxia]] and toxins .

- **Failure of Energy-Dependent Pumps:** Reduced oxidative phosphorylation depletes ATP, causing the Na+/K+ ATPase pump on the plasma membrane to fail. This leads to an intracellular accumulation of sodium and an efflux of potassium, followed by an osmotic influx of water resulting in cellular swelling (hydropic change) .
- **Altered Cellular Metabolism:** With low oxygen, cells switch to [[anaerobic glycolysis]] to generate ATP. This rapidly depletes [[glycogen]] stores and leads to the accumulation of [[Lactic Acid Formation|lactic acid]] . The resulting drop in intracellular pH causes widespread enzyme dysfunction and chromatin clumping .
- **Structural Disruption:** Progressive ATP depletion causes ribosomes to detach from the rough endoplasmic reticulum (RER), leading to a significant reduction in protein synthesis . Misfolded proteins begin to accumulate.
- **Mitochondrial Permeability Transition Pore (MPTP):** Severe injury leads to the opening of the MPTP, resulting in the loss of mitochondrial membrane potential and failure of oxidative phosphorylation . [[Cytochrome C]] may also leak into the cytosol, activating pro-apoptotic pathways .

#### 2. Disturbance of Calcium Homeostasis

Normal cells maintain a very low concentration of cytosolic [[calcium]] compared to the extracellular fluid. Ischemia and specific toxinscause an influx of extracellular calcium across the plasma membrane and the release of sequestered calcium from intracellular stores (like themitochondria and [[endoplasmic reticulum]]) .

Increased cytosolic calcium acts as a "second messenger of death" by pathologically activating multiple destructive enzymes:

- **[[Phospholipases]]:** Promote cell membrane and organelle membrane damage by degrading membrane phospholipids .
- **Proteases:** Break down both membrane proteins and the [[cytoskeleton]], leading to loss of structural integrity .
- **Endonucleases:** Cleave DNA and cause chromatin fragmentation .
- **ATPases:** Accelerate the depletion of already critically low ATP reserves .

#### 3. Oxidative Stress (Accumulation of Free Radicals)

Cell injury often involves the generation of [[Reactive Oxygen Species]] (ROS), such as superoxide, [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]], and hydroxyl radicals . An imbalance between free radical generation and the cell's antioxidant defense mechanisms (e.g., [[superoxide dismutase]], [[catalase]], and glutathione peroxidase) results in [[oxidative stress]] .

Free radicals damage cells via three primary reactions:

1.  **[[Lipid Peroxidation]]:** ROS attack the double bonds of polyunsaturated fatty acids in membrane lipids, propagating a chain reaction that destroys plasma and organelle membranes .
2.  **Oxidative Modification of Proteins:** ROS promote abnormal cross-linking of [[Protein|proteins]] and degradation of the polypeptide backbone, impairing enzymatic functions and causing protein misfolding .
3.  **DNA Lesions:** Free radicals cause single- and double-strand breaks in DNA, promoting mutations and triggering [[apoptosis]] .

#### 4. Defects in Membrane Permeability

Loss of selective membrane permeability is a central feature of irreversible cell injury and culminates in [[Tissue Necrosis|necrosis]] .

- **Plasma Membrane Damage:** Results in the loss of osmotic balance, leakage of cellular contents, and the release of damage-associated molecular patterns (DAMPs) such as ATP and uric acid into the extracellular space, which trigger inflammation .
- **Lysosomal Membrane Damage:** Leads to the leakage of [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]] (RNases, DNases, proteases, glucosidases) into the cytosol. These acid hydrolases become activated in the acidic intracellular environment and enzymatically digest the cell components .

#### 5. Damage to DNA and Proteins

Cells possess surveillance mechanisms that monitor damage to DNA and the fidelity of protein synthesis.

- **DNA Damage:** If DNA is too severely damaged (e.g., via radiation, ROS, or certain drugs) to be repaired, the cell initiates a suicide program via apoptosis to prevent the proliferation of mutated cells .
- **ER Stress:** The accumulation of misfolded proteins inside the endoplasmic reticulumactivates a compensatory mechanism called theunfolded protein response . If the accumulation is overwhelming and adaptation fails, the cell undergoes apoptosis .

---

**Mnemonic to Remember the Mechanisms of Cell Injury:**
Think of the phrase **MAD COP** to easily recall the intracellular targets and events:

- **M**embrane damage (Plasma & Lysosomal)
- **A**TP depletion (Mitochondrial failure)
- **D**NA damage
- **C**alcium influx (Loss of homeostasis)
- **O**xidative stress (ROS accumulation)
- **P**rotein misfolding (ER stress)

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of biochemical events in hypoxic cell injury leading to ATP depletion, calcium influx, reactive oxygen species generation, and eventual cellular necrosis

### Clinical Enzyme Markers of Cell Damage

When cell membranes are irreparably damaged, intracellular contents leak into the bloodstream. Pathologists and clinicians use these specific serum enzymes as biomarkers to identify the organ undergoing necrosis .

| Enzyme/Biomarker                                                      | Principal Disease/Condition Indicated                                                                                                     |
| :-------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Aspartate transaminase\|Aspartate aminotransferase]]** (AST/SGOT) | Diffuse liver cell necrosis (e.g., viral hepatitis, alcoholic liver disease), Acute [[Myocardial Infarction)\|myocardial infarction]] |
| **[[Alanine transaminase\|Alanine aminotransferase]]** (ALT/SGPT)     | Specific for liver cell damage (e.g., viral hepatitis)                                                                                   |
| **Creatine kinase-MB** (CK-MB)                                        | Acute myocardial infarction, [[myocarditis]]                                                                                            |
| **Cardiac troponin** (cTnI, cTnT)                                     | Highly specific for Acute myocardial infarction                                                                                         |
| **[[Pancreatic amylase\|Amylase]]** and **[[Lipase]]**                | Acute [[Acute Pancreatitis\|pancreatitis]]                                                                                                |
| **Lactic dehydrogenase** (LDH)                                        | Acute myocardial infarction, myocarditis, skeletal muscle injury                                                                      |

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
