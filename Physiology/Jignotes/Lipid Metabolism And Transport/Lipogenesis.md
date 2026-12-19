---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 736
---

# Lipogenesis

### Overview of Lipogenesis

Lipogenesis encompasses the biochemical pathways of *de novo* [[Lipogenesis|fatty acid synthesis]] and subsequent triglyceride formation (esterification). It primarily occurs during the digestive phase (fed state) when energy and nutrient supplies are abundant. 

**Primary Sites:**
*   **Liver** ([[Bilirubin Metabolism|hepatocytes]]): The major site for *de novo* synthesis of [[fatty acids]] and [[triglycerides]].
*   **Adipose tissue** (adipocytes): The primary site for long-term lipid storage.

### Key Steps of De Novo Fatty Acid Synthesis

> [!warning] Diagram Alert
> flowchart showing the sequence of lipogenesis from mitochondrial citrate cleavage to cytosolic palmitoyl CoA formation

#### 1. Transfer of Acetyl CoA to the [[Cytosol]]
*   Acetyl CoA is produced in the [[mitochondria]] but cannot directly cross the inner mitochondrial membrane.
*   It condenses with [[oxaloacetate]] to form [[citrate]], which is safely transported out into the cytosol.
*   In the cytosol, the enzyme **ATP-citrate lyase** cleaves the citrate back into acetyl CoA and oxaloacetate.

#### 2. Carboxylation of Acetyl CoA (Rate-Limiting Step)
*   The committed, rate-limiting step of lipogenesis is the conversion of acetyl CoA to **malonyl CoA**.
*   This reaction is catalyzed by the enzyme **[[acetyl-CoA carboxylase]]**.

#### 3. Fatty Acid Chain Elongation
*   Malonyl CoA provides 2-carbon acetyl groups for the repetitive elongation of the fatty acid chain.
*   This iterative building process is catalyzed by a large multi-enzyme complex known as **fatty acid synthase**.
*   The final primary product is typically the 16-carbon saturated fatty acid, **palmitoyl CoA**.

#### 4. Desaturation
*   If unsaturated fatty acids are required by the body, the enzyme **palmitoyl-CoA desaturase** introduces double bonds into the hydrocarbon chain.

### Triglyceride Synthesis (Esterification)
Once free fatty acids are synthesized, they must be converted into a storage-friendly, non-toxic form.
*   Three fatty acyl chains are esterified to a [[glycerol]] backbone.
*   The glycerol backbone is derived from **glycerol-3-phosphate**, which is generated as a byproduct of [[glycolysis]].
*   The resulting **triglycerides** are the primary storage form of [[lipids]] in the body.

### Hormonal Regulation of Lipogenesis

[[Insulin]] is the primary anabolic hormone that drives lipogenesis during the fed state, while counter-regulatory hormones (such as [[glucagon]] and [[catecholamines]]) strongly inhibit it. Insulin acts largely via the transcription factor **SREBP1C** (Sterol Regulatory Element-Binding Protein 1c) to upregulate the genetic expression of lipogenic enzymes.

| Enzyme / Protein | Function in Lipogenesis | Effect of Insulin | Mechanism of Regulation |
| :--- | :--- | :--- | :--- |
| **ATP-citrate lyase** | Converts citrate to acetyl CoA in the cytosol | Stimulates | Increases gene expression via SREBP1C |
| **Acetyl-CoA carboxylase** | Converts acetyl CoA to malonyl CoA | Stimulates | Increases gene expression via SREBP1C; Activates enzyme via dephosphorylation |
| **Fatty acid synthase** | Elongates the chain to form palmitoyl CoA | Stimulates | Increases gene expression via SREBP1C |
| **Palmitoyl-CoA desaturase**| Produces unsaturated fatty acids | Stimulates | Direct enzymatic stimulation |
| **[[Glucose Transporters\|GLUT4]]** | Transports [[glucose]] into adipocytes to provide glycerol-3-phosphate | Stimulates | Triggers translocation of GLUT4 to the cell membrane |

*Mnemonic for Lipogenesis Steps & Key Enzymes:*
**A**lways **A**im **F**or **T**riglycerides!
*   **A**TP-citrate lyase (moves substrate to cytosol)
*   **A**cetyl-CoA carboxylase (rate-limiting step)
*   **F**atty acid synthase (builds the chain)
*   **T**riglyceride synthesis (esterification for storage)

### Transport and Storage of Synthesized Lipids

Newly synthesized triglycerides in the liver cannot remain there permanently without causing hepatotoxicity (fatty liver disease). They are methodically packaged for transport to peripheral tissues.

1.  **Packaging:** Intrahepatic triglycerides, along with [[cholesterol]] and apoproteins, are packaged into **very low-density lipoprotein** (VLDL) particles.
2.  **Export & Transport:** [[Very low density Lipoprotein|VLDL]] is secreted into the bloodstream to deliver its lipid cargo to peripheral tissues.
3.  **Uptake:** In the capillary beds of skeletal muscle, [[cardiac muscle]], and adipose tissue, the enzyme **[[lipoprotein lipase]]** breaks down the VLDL triglycerides into free fatty acids.
4.  **Storage vs. Usage:** The free fatty acids enter adipocytes to be re-esterified and stored as triglycerides, or they enter muscle cells to undergo beta-oxidation for immediate energy.

*Mnemonic for Lipoprotein Transport:*
**VLDL** = **V**ery **L**arge **D**elivery of **L**ipids (from the liver to the periphery).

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
