---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 281
---

# NAD

### Nicotinamide Adenine Dinucleotide (NAD) in the Electron Transport Chain

Nicotinamide adenine dinucleotide (NAD) is an essential, energy-rich coenzyme derived from [[Vitamin B3|Niacin]] (Vitamin B3). It plays a central role as a universal [[Squalene Pathway\|electron carrier]] in cellular respiration, shuttling reducing equivalents from metabolic pathways directly into the Electron Transport Chain (ETC) for ATP synthesis.

#### Core Functions of NAD in Energy Metabolism
*   **Electron Acceptor:** In its oxidized form, NAD+ acts as an electron acceptor in various catabolic pathways (like [[glycolysis]], the [[Citric Acid Cycle]], and [[beta-oxidation]]).
*   **Electron Donor:** In its reduced form, [[NADH]] serves as a potent electron donor, carrying high-energy electrons to the mitochondrial Electron Transport Chain. 
*   **Hydride Transfer:** NAD+ accepts a hydride ion (one proton and two electrons) from oxidized substrates to become NADH.

> [!warning] Diagram Alert
> flow of electrons from NADH through Complex I to Coenzyme Q in the inner mitochondrial membrane

#### Interaction with the Electron Transport Chain (ETC)
The Electron Transport Chain is located in the [[ATP Synthase|inner mitochondrial membrane]] and consists of multi-protein complexes. The role of NADH in this chain is highly specific and critical for [[Oxidative Phosphorylation\|oxidative phosphorylation]]:

*   **Entry Point (Complex I):** NADH donates its pair of electrons exclusively to [[Complex I]], also known as NADH-CoQ oxidoreductase or NADH dehydrogenase.
*   **Electron Transfer:** Electrons are transferred from NADH to flavin mononucleotide (FMN), then through a series of iron-sulfur clusters (Fe-S), and finally to [[Coenzyme Q]] (Ubiquinone).
*   **Proton Pumping:** The energy released during the transfer of electrons from NADH through Complex I is used to pump 4 protons (H+) from the mitochondrial matrix into the intermembrane space. This contributes heavily to the [[proton motive force]] required for ATP synthesis.

#### ATP Yield from NADH Oxidation
The energetic yield of NADH depends on its origin and the pathways utilized during oxidative phosphorylation:
*   **Mitochondrial NADH:** The oxidation of 1 molecule of mitochondrial NADH through the ETC ultimately drives the synthesis of **2.5 ATP** (historically taught as 3 ATP).

#### Shuttle Systems for Cytosolic NADH
NADH generated in the [[cytosol]] (e.g., during glycolysis) cannot directly cross the inner mitochondrial membrane. To harvest its energy, the electrons are transferred into the mitochondria via specific shuttle mechanisms:

1.  **Malate-Aspartate Shuttle**
    *   **Location:** Primarily highly active in the liver, kidneys, and [[heart]].
    *   **Mechanism:** Cytosolic NADH reduces [[oxaloacetate]] to malate, which enters the mitochondria. Inside, malate is oxidized back to oxaloacetate, recreating mitochondrial NADH.
    *   **Energy Yield:** Generates **2.5 ATP** per molecule of cytosolic NADH.

2.  **Glycerol-3-Phosphate Shuttle**
    *   **Location:** Operates mainly in skeletal muscle and the brain.
    *   **Mechanism:** Transfers electrons from cytosolic NADH to mitochondrial FAD, bypassing Complex I entirely and entering the ETC at Coenzyme Q.
    *   **Energy Yield:** Generates only **1.5 ATP** (historically 2 ATP) per cytosolic NADH because it skips the proton pumping of Complex I.

> **Mnemonic for Shuttle Yields:**
> "**M**alate gives **M**ore (2.5 ATP), **G**lycerol gives **G**rotesquely less (1.5 ATP)."

#### Key NAD-Dependent Enzymes
Several critical dehydrogenases rely on the NAD+/NADH redox pair to function effectively across different metabolic pathways.

| Enzyme | Metabolic Pathway | Function |
| :--- | :--- | :--- |
| **Glyceraldehyde-3-phosphate dehydrogenase** | Glycolysis | Produces cytosolic NADH. |
| **[[Pyruvate dehydrogenase complex]]** | Link Reaction | Converts [[pyruvate]] to Acetyl-CoA; yields NADH. |
| **[[Isocitrate dehydrogenase]]** | [[Citric Acid Cycle\|TCA Cycle]] | Key regulatory step; yields NADH. |
| **[[Alpha-ketoglutarate dehydrogenase]]** | TCA Cycle | Oxidative decarboxylation; yields NADH. |
| **Malate dehydrogenase** | TCA Cycle | Regenerates oxaloacetate; yields NADH. |
| **[[Lactate dehydrogenase]]** | Anaerobic Glycolysis | Uses NADH to reduce pyruvate to [[Lactic Acid Formation\|lactic acid]]. |
| **Beta-hydroxyacyl CoA dehydrogenase** | Beta-oxidation of Fatty Acids | Yields NADH during lipid breakdown. |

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
