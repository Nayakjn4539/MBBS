---
status: pending
tags: []
subject: Biochemistry
topic: Cholesterol
up: 386
---

# SREBP pathway

### SREBP Pathway in Cholesterol Regulation

Sterol regulatory element-binding protein ([[SREBP pathway|SREBP]]) refers to a family of crucial transcription factors that govern cellular lipid homeostasis by regulating the expression of genes involved in cholesterol and fatty acid synthesis. This pathway allows cells to tightly monitor and adjust their internal lipid levels.

#### Key Components of the SREBP System
*   **SREBP-1c:** Primarily regulates the transcription of genes involved in [[Lipogenesis|fatty acid synthesis]] and is stimulated by [[insulin]]. 
*   **SREBP-2:** Specifically targets and activates the transcription of genes involved in [[cholesterol synthesis]] and cellular uptake.
*   **SCAP (SREBP cleavage-activating protein):** An integral membrane protein that functions as an intracellular cholesterol sensor.
*   **Insig (Insulin-induced gene protein):** A regulatory protein that interacts with SCAP within the [[endoplasmic reticulum]] to prevent the migration of the SREBP complex when sterols are abundant.
*   **SRE (Sterol regulatory element):** A specific recognition sequence on the [[DNA]] located in the promoter regions of target genes.
*   **Site-1 protease (S1P)** and **Site-2 protease (S2P):** Distinct proteases located in the [[Golgi apparatus]] that sequentially cleave SREBP to release its active form.

> [!warning] Diagram Alert
> Flowchart illustrating the SREBP pathway highlighting the movement of the SCAP-SREBP complex from the endoplasmic reticulum to the Golgi apparatus under low cholesterol conditions, followed by cleavage via S1P and S2P, and translocation of the active fragment to the nucleus

#### Mechanism of Action: Low Intracellular Cholesterol State
When cellular cholesterol levels decline, the pathway is activated to synthesize more lipids:
1.  **Sensing:** The cholesterol sensor SCAP detects the scarcity of sterols and dissociates from Insig.
2.  **Migration:** The SREBP-SCAP complex is packaged into transport vesicles by secretory proteins and escorted from the endoplasmic reticulum to the Golgi apparatus.
3.  **Proteolysis:** Inside the Golgi, SREBP is subjected to sequential cleavage by two enzymes: first by Site-1 protease (S1P), and then by Site-2 protease (S2P).
4.  **Nuclear Translocation:** This dual cleavage releases the active, water-soluble N-terminal regulatory domain of SREBP, which then migrates into the [[nucleus]].
5.  **Gene Activation:** The N-terminal fragment binds to the SRE on the DNA, acting as a transcriptional activator to turn on the expression of target genes.

#### Mechanism of Action: High Intracellular Cholesterol State
When cellular cholesterol levels are sufficiently high, the pathway shuts down to prevent toxic accumulation:
1.  **Sensing and Anchoring:** Excess cholesterol binds to SCAP, which promotes the interaction between the C-terminal domain of SCAP and the Insig protein.
2.  **Retention:** The entire SREBP-SCAP-Insig complex is firmly retained within the endoplasmic reticulum membrane.
3.  **Suppression:** Because the complex cannot migrate to the Golgi apparatus, SREBP is not cleaved by S1P and S2P, preventing the regulatory domain from entering the nucleus.
4.  **Degradation:** Any existing active SREBP domains already in the nucleus are tagged with ubiquitin and subjected to rapid degradation by the [[proteasome]], leading to a swift shutdown of cholesterol-synthesizing genes.

| Cellular Cholesterol State | SCAP Interaction | Subcellular Location of SREBP | Cleavage by S1P & S2P | Gene Transcription |
| :--- | :--- | :--- | :--- | :--- |
| **Low** | Dissociates from Insig | Golgi apparatus | Yes | **Active (ON)** |
| **High** | Binds to Insig | Endoplasmic reticulum | No | **Inactive (OFF)** |

#### Target Genes Upregulated by SREBP-2
Once in the nucleus, SREBP-2 upregulates the transcription of several critical proteins involved in the cholesterol biosynthetic pathway:
*   **[[HMG-CoA reductase]]:** The rate-limiting and highly regulated enzyme in cholesterol biosynthesis.
*   **HMG-CoA synthase (cytosolic):** Catalyzes an early step in the formation of [[Mevalonate Pathway|mevalonate]].
*   **Squalene synthase:** Catalyzes the condensation of farnesyl pyrophosphate to form squalene.
*   **[[High Density Lipoprotein\|LDL receptor]]:** Increases receptor-mediated endocytosis of [[Low-Density Lipoproteins\|low-density lipoprotein]] ([[Low Density Lipoprotein|LDL]]), enhancing the clearance of cholesterol from the bloodstream into the cell.

#### Hormonal Regulation of the Pathway
The SREBP pathway is also heavily influenced by the fed/fasting state of the body:
*   **Insulin:** Stimulates the synthesis of SREBP-1c, upregulating the transcription of genes for lipogenesis (such as fatty acid synthase and [[acetyl-CoA carboxylase]]) to store excess dietary carbohydrates as fat.
*   **[[Glucagon]]:** Depresses the synthesis of SREBP-1c, ensuring that energy-consuming lipid synthesis is halted during fasting states.

> **Mnemonic for SREBP Pathway Proteins:**
> *   **SCAP**: **S**enses **C**holesterol **A**nd **P**romotes (movement to the Golgi).
> *   **IN**sig: Keeps the complex **IN** the ER (inhibits migration).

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
