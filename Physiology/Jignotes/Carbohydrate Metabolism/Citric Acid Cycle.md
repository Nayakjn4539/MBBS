---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 708
---

# Citric Acid Cycle

#### Location and Pre-requisites
*   **Intracellular Site:** The Citric Acid Cycle (also known as the [[Citric Acid Cycle\|TCA cycle]] or [[Citric Acid Cycle|Krebs cycle]]) takes place exclusively within the mitochondrial matrix. 
*   **Pre-requisites:** The initial breakdown of macronutrients, such as [[carbohydrates]], [[fats]], and [[Protein|proteins]], occurs in the [[cytoplasm]]. The final breakdown products enter the [[mitochondria]] as [[Acetyl-CoA carboxylase\|acetyl-CoA]], which serves as the primary fuel for the cycle.

#### Core Reactions and Cycle Progression
The cycle consists of a continuous series of enzymatic reactions that decompose acetyl-CoA to extract energy.
1.  **Initiation:** The cycle begins when acetyl-CoA combines with oxaloacetic acid (or [[oxaloacetate]]) to form citric acid (or [[citrate]]). During this condensation step, the co-enzyme A portion of the molecule is released and can be repeatedly reused to form additional quantities of acetyl-CoA.
2.  **Continuation:** Throughout successive stages of the cycle, multiple water molecules are added to the intermediates. Simultaneously, carbon dioxide and highly reactive hydrogen atoms are released.
3.  **Completion:** At the end of the reaction chain, oxaloacetic acid is re-formed, allowing the cycle to seamlessly continue repeatedly as new acetyl-CoA molecules arrive.

> [!warning] Diagram Alert
> circular flowchart showing the intermediates of the citric acid cycle including oxaloacetate citrate alpha-ketoglutarate succinyl-coa fumarate and the entry of acetyl-coa

#### Key Intermediates
Although the cycle operates as a continuous loop, several critical metabolic intermediates serve as vital junction points for other metabolic pathways, such as [[gluconeogenesis]] and [[transamination]].
*   Citrate
*   alpha-Ketoglutarate
*   Succinyl-CoA
*   Fumarate
*   Oxaloacetate

> **Mnemonic for TCA Cycle Intermediates:**
> **C**itrate **I**s **K**rebs' **S**tarting **S**ubstrate **F**or **M**aking **O**xaloacetate
> (*Citrate, Isocitrate, alpha-Ketoglutarate, Succinyl-CoA, Succinate, Fumarate, Malate, Oxaloacetate*)

#### Energy Production and Yield
The central purpose of the Citric Acid Cycle is to extract energy via the targeted release of hydrogen atoms.
*   **Hydrogen Release:** For every original molecule of [[glucose]] metabolized, a total of 24 hydrogen atoms are released throughout cellular respiration: 4 during [[glycolysis]], 4 during the formation of acetyl-CoA, and 16 directly from the Citric Acid Cycle.
*   **Enzymatic Action:** These hydrogen atoms are released in controlled packets of two, a process catalyzed by specific protein enzymes known as dehydrogenases.
*   **Coenzyme Reduction:** Twenty of these 24 hydrogen atoms immediately combine with nicotinamide adenine dinucleotide (NAD+), a derivative of the vitamin [[Vitamin B3|niacin]], to form [[NADH]]. The cycle also generates the electron carrier FADH2.
*   **Oxidative Phosphorylation:** The generated NADH and FADH2 carry highly reactive hydrogen atoms to the [[electron transport chain]] located on the mitochondrial cristae. Here, they combine with oxygen to form H2O. This terminal event releases a tremendous amount of energy, which is utilized by the enzyme ATP synthetase to convert [[Adenosine Diphosphate\|ADP]] to [[Adenosine Triphosphate|ATP]].
*   **Final End Products:** The ultimate end products of the Citric Acid Cycle and its associated oxidative pathways are CO2, H2O, and large amounts of ATP.

#### Integration with Other Metabolic Pathways
The Citric Acid Cycle is an amphibolic pathway, meaning it acts as a central hub for both [[Glutamic acid#Catabolism|catabolism]] (breakdown) and anabolism (synthesis). 
*   **Amino Acid Metabolism:** Various [[amino acids]] have specific entry points into the cycle, allowing them to be utilized for energy or transaminated into other essential molecules.
    *   [[Glutamic acid|Glutamate]], [[Histidine]], [[Proline]], and [[Arginine]] enter via alpha-Ketoglutarate.
    *   [[Isoleucine]], [[Methionine]], and [[Valine]] enter via Succinyl-CoA.
    *   [[Tyrosine]] and [[Phenylalanine]] enter via Fumarate.
    *   Aspartate and [[Asparagine]] enter via Oxaloacetate.
*   **Gluconeogenesis:** Intermediates such as oxaloacetate can be siphoned off the cycle to synthesize glucose through the main pathway of gluconeogenesis.
*   **Fatty Acid Synthesis:** During the digestive phase, excess acetyl-CoA is transferred from the mitochondria to the [[cytosol]] in the form of citrate. Once in the cytosol, the enzyme ATP-citrate lyase converts it back to acetyl-CoA for de novo lipogenesis.

#### Summary of Cellular Energy Currency

| Substrate / Pathway | Primary Location | Key Output Molecules | Primary Function |
| :--- | :--- | :--- | :--- |
| **Glycolysis** | Cytoplasm | [[Pyruvate]], NADH, ATP | Initial breakdown of glucose |
| **Acetyl-CoA Formation** | Mitochondria | Acetyl-CoA, NADH, CO2 | Prepares substrates for the Krebs cycle |
| **Citric Acid Cycle** | Mitochondrial Matrix | NADH, FADH2, GTP/ATP, CO2 | Generates high-energy electron carriers |
| **[[Oxidative Phosphorylation]]** | Inner Mitochondrial Membrane | ATP, H2O | Uses electron carriers to produce massive amounts of ATP |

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
