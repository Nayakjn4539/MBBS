---
status: pending
tags: []
subject: Pathology
topic: The Cell As A Unit Of Health And Disease
up: 14
---

# Mitochondrial Function

[[Mitochondria]] are highly dynamic, membrane-bound organelles that play a central role in both cellular survival and death. They are often described as the "powerhouses" of the cell, but their functions extend far beyond simple energy production, deeply influencing [[cellular metabolism]], [[oxidative stress]], and [[apoptosis]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the roles of mitochondria including ATP generation from carbohydrate/fatty acid substrates, intermediary metabolism, and pathways triggering apoptosis and necrosis

#### 1. Energy Generation and Cellular Metabolism
The primary physiologic role of mitochondria is the efficient generation of [[adenosine triphosphate]] (ATP) through [[Oxidative Phosphorylation\|oxidative phosphorylation]]. 
*   **Normal Energy Production:** Under normal conditions, oxidative phosphorylation efficiently generates 36 to 38 ATP molecules per glucose molecule. This process "burns" substrates completely to CO2 and H2O. Highly active tissues, such as [[cardiac muscle]], possess abundant mitochondria to meet immense ATP demands.
*   **The Warburg Effect (Aerobic Glycolysis):** Rapidly dividing cells, including both benign proliferating cells and malignant tumor cells, alter their mitochondrial metabolism. They increase the uptake of [[glucose]] and [[glutamine]] and switch to aerobic glycolysis. While this yields only 2 net ATP molecules per glucose molecule, it provides essential carbon moieties ("building blocks") required to synthesize [[lipids]], [[amino acids]], [[Protein|proteins]], and [[nucleic acids]] for cell growth. 
*   **Intermediary Metabolism:** In addition to ATP, mitochondria serve as a critical source of substrates necessary for building essential cellular macromolecules. 

#### 2. Regulation of Cell Death
Mitochondria are the central arbiters of cell life-and-death decisions, participating in both [[Tissue Necrosis|necrosis]] and apoptosis.

| Feature | Mechanism in Mitochondrial Injury | Cellular Outcome |
| :--- | :--- | :--- |
| **Membrane Permeability Transition** | Toxic or ischemic injury induces a pore in the mitochondrial membrane, dissipating the intermembrane proton gradient. This leads to a severe loss of ATP generation. | **Necrosis** |
| **Mitochondrial Outer Membrane Permeabilization (MOMP)** | Intracellular signaling (intrinsic/extrinsic) forms oligomerized Bax and Bak protein pores. This facilitates the release of [[cytochrome C]] from the electron transport chain into the cytosol. | **Apoptosis** |

*Mechanism of Apoptosis:* Once released into the cytosol, cytochrome C stabilizes a multisubunit complex called the apoptosome. This complex promotes the activation of caspases, ultimately leading to programmed cell death. 

#### 3. Generation of Reactive Oxygen Species (ROS)
During normal oxidative phosphorylation, a small fraction of oxygen is partially reduced, generating [[reactive oxygen species]] (ROS). 
*   While low levels of ROS are normal, excess production or decreased scavenging leads to oxidative stress.
*   These free radicals can be highly injurious to cellular components, particularly causing lipid peroxidation of cell membranes, DNA damage, and protein misfolding.

#### 4. Mitochondrial Genetics and Disease
Mitochondria contain their own distinct circular DNA (mtDNA) and [[ribosomes]].
*   **Genome Structure:** Human mtDNA contains 37 genes. 
    *   22 genes are transcribed into transfer RNAs (tRNAs).
    *   2 genes encode ribosomal RNAs (rRNAs).
    *   13 genes encode for polypeptide subunits of the respiratory chain enzymes.
*   **Mitochondrial Disorders:** Because mtDNA primarily encodes enzymes involved in oxidative phosphorylation, mutations exert their most deleterious effects on organs highly dependent on this energy pathway. 
    *   Commonly affected organs include the [[central nervous system]], skeletal muscle, cardiac muscle, liver, and kidneys.
*   **Heteroplasmy:** Each mitochondrion contains thousands of copies of mtDNA. Deleterious mutations typically affect only a fraction of these copies. This coexistence of wild-type and mutant mtDNA within the same cell or tissue is termed heteroplasmy. A threshold number of mutant mtDNAs must be present to produce clinical disease. 

***

**Mnemonic to remember Mitochondrial Functions:**
Think of the mitochondria as the cell's **M.E.A.R.** (like a mirror reflecting cell health):
*   **M**etabolism (Intermediary metabolism for building blocks)
*   **E**nergy (ATP production via oxidative phosphorylation)
*   **A**poptosis & Cell Death (Release of Cytochrome C, Membrane permeability transition)
*   **R**eactive Oxygen Species (ROS generation)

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
