---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 362
---

# Fatty Acid Synthase Complex

### Fatty Acid Synthase Complex (FAS Complex)

The Fatty Acid Synthase Complex is a highly specialized, multifunctional enzyme complex responsible for the *de novo* synthesis of [[fatty acids]] (primarily the 16-carbon saturated fatty acid, palmitic acid). This biosynthetic process is also referred to as [[lipogenesis]] and operates almost exclusively within the [[cytosol]] of cells (predominantly in the liver, adipose tissue, kidneys, brain, and lactating mammary glands).

#### Structural Organization
*   **Dimeric Structure:** The mammalian fatty acid synthase functions as a **homodimer**, meaning it consists of two identical polypeptide monomers.
*   **Orientation:** The two monomers are arranged in an antiparallel, **"head-to-tail"** orientation. 
*   **Enzymatic Composition:** A single mammalian monomer is encoded by a single gene but possesses **7 distinct enzyme activities** along with one acyl carrier protein (ACP).
*   **Critical Functional Groups:** The coordinated action of the complex depends on two essential active sulfhydryl groups (–SH groups) acting as carriers for acyl intermediates:
    1.  **ACP-SH:** The sulfhydryl group of the 4'-phosphopantetheine moiety (which contains the vitamin [[pantothenic acid]]) attached to the acyl carrier protein.
    2.  **KS-SH:** The sulfhydryl group belonging to a [[cysteine]] residue on the enzyme beta-ketoacyl synthase.

> [!warning] Diagram Alert
> structural organization of the fatty acid synthase complex homodimer showing head to tail arrangement and functional domains

#### Functional Domains of the FAS Complex
The 7 enzymes and the acyl carrier protein within each monomer are spatially organized into three distinct functional domains:

| Domain | Functional Unit | Corresponding Enzymes | Key Functions |
| :--- | :--- | :--- | :--- |
| **Domain 1** | **Condensing Unit** | Acetyl transacylase (AT)<br>Malonyl transacylase (MT)<br>Beta-ketoacyl synthase (KS) / Condensing Enzyme | Acts as the initial substrate binding site.<br>Catalyzes the condensation of [[Acetyl-CoA carboxylase\|acetyl-CoA]] and malonyl-CoA. |
| **Domain 2** | **Reduction Unit** | Beta-ketoacyl reductase (KR)<br>Dehydratase (DH)<br>Enoyl reductase (ER)<br>Acyl carrier protein (ACP) | Performs the repetitive reduction and dehydration steps necessary to saturate the growing hydrocarbon chain. Requires [[NADPH]]. |
| **Domain 3** | **Releasing Unit** | Thioesterase (TE) / Deacylase | Cleaves the final synthesized fatty acid (e.g., palmitate) from the complex, releasing it into the cytosol. |

> **Funny & Easy Mnemonic to remember the FAS Complex Enzymes!**
> *"**A**unt **M**ary **K**eeps **K**icking **D**ogs **E**very **T**uesday"*
> **A** = Acetyl transacylase
> **M** = Malonyl transacylase
> **K** = Ketoacyl synthase (Condensing enzyme)
> **K** = Ketoacyl reductase
> **D** = Dehydratase
> **E** = Enoyl reductase
> **T** = Thioesterase

#### Mechanism of Action
The fatty acid synthase complex synthesizes fatty acids by adding two-carbon units sequentially to a growing hydrocarbon chain. 
*   **Primer:** The process begins with a single molecule of acetyl-CoA.
*   **Carbon Donor:** Subsequent two-carbon units are donated by malonyl-CoA (which loses a carbon dioxide molecule during condensation to drive the reaction forward).
*   **Reductant:** The sequence heavily utilizes NADPH as the reducing agent (primarily supplied by the [[Energetics of HMP Shunt Pathway|HMP shunt]] and malic enzyme).

Once the initial substrates are bound, the synthesis follows a repetitive **four-step cyclic pathway** (often referred to as Lynen's spiral):
1.  **Condensation:** Catalyzed by beta-ketoacyl synthase. The acetyl group condenses with the malonyl group, releasing $CO_2$ and forming a 4-carbon intermediate.
2.  **Reduction:** Catalyzed by beta-ketoacyl reductase. Reduces the beta-keto group to a hydroxyl group using NADPH.
3.  **Dehydration:** Catalyzed by dehydratase. Removes a water molecule to form a double bond.
4.  **Reduction:** Catalyzed by enoyl reductase. Reduces the double bond to form a saturated acyl group using a second NADPH.

This 4-step cycle repeats (a total of 7 cycles) until a 16-carbon palmitoyl-ACP is formed. Finally, thioesterase cleaves the thioester bond to release free palmitic acid.

> [!warning] Diagram Alert
> the four repetitive steps of fatty acid synthesis showing condensation reduction dehydration and reduction cycle

#### Stoichiometry of Palmitate Synthesis
To synthesize one molecule of the 16-carbon palmitate, the overall reaction catalyzed by the fatty acid synthase complex is:

*1 Acetyl-CoA + 7 Malonyl-CoA + 14 NADPH + 14 $H^+$  $\rightarrow$  1 Palmitate + 7 $CO_2$ + 14 $NADP^+$ + 8 Coenzyme A + 6 $H_2O$*

#### Advantages of the Multienzyme Complex
Having multiple enzyme activities clustered on a single polypeptide chain offers highly significant biochemical advantages to eukaryotic cells:
*   **High Efficiency:** Reaction intermediates are covalently bound to the acyl carrier protein and swung directly from one active site to the next without leaving the complex.
*   **No Permeability Barriers:** Intermediates do not diffuse away into the cytosol, preventing side reactions and eliminating transit time.
*   **Coordinated Synthesis:** Because the entire complex is coded by a single gene, all constituent enzymes are synthesized simultaneously in equimolar concentrations.
*   **Protection of Intermediates:** Unstable intermediate compounds are protected from competing cellular reactions.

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
