---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 365
---
# Reactions of the fatty acid synthase

### Reactions of the [[Fatty Acid Synthase Complex]]

The Fatty Acid Synthase (FAS) is a large multifunctional enzyme complex located in the [[cytosol]] that catalyzes the *de novo* synthesis of long-chain [[fatty acids]], primarily palmitate (16C). 

#### Structure of the Mammalian FAS Complex
In mammals, the [[Multienzyme Complex|FAS complex]] exists as a homodimer consisting of two identical polypeptide monomers arranged in a "head-to-tail" (X-shape) configuration. This arrangement allows the functional coupling of the two subunits. 

Each monomer contains **six distinct enzymatic activities** and a critical non-enzymatic protein domain called the Acyl Carrier Protein (ACP). The ACP contains the vitamin derivative [[pantothenic acid]] in the form of 4'-phosphopantetheine, which provides a highly reactive sulfhydryl group (Pan-SH). A second key sulfhydryl group is located on a cysteine residue of the ketoacyl synthase enzyme (Cys-SH).

> [!warning] Diagram Alert
> diagram showing the homodimeric head-to-tail structure of the fatty acid synthase complex highlighting the ACP and Cys-SH domains

| Enzyme/Protein Domain | Function / Activity in the Complex, |
| :--- | :--- |
| **Malonyl-acetyl transacylase** | Transfers the starting Acetyl-CoA and subsequent Malonyl-CoA units to the complex |
| **Ketoacyl synthase (Condensing enzyme)** | Catalyzes the condensation of the acetyl (or acyl) group with the malonyl group |
| **Ketoacyl reductase** | Reduces the beta-keto group to a hydroxyl group |
| **Dehydratase** | Removes a molecule of water to create a double bond |
| **Enoyl reductase** | Reduces the double bond to form a saturated acyl chain |
| **Thioesterase (Deacylase)** | Cleaves the final 16-carbon palmitate from the FAS complex |
| **Acyl Carrier Protein (ACP)** | Anchors the growing fatty acyl chain via a thioester linkage during the synthesis |

#### The Reaction Sequence (Lynen's Spiral)
The synthesis of fatty acids proceeds in a cyclic, repeating sequence of four fundamental reactions. Before the cycle begins, the complex must be "primed". 

**1. Priming Phase**
*   A priming molecule of Acetyl-CoA transfers its two-carbon acetyl group to the Pan-SH group of ACP, and it is subsequently transferred to the Cys-SH group of the ketoacyl synthase.
*   A three-carbon Malonyl-CoA (formed previously by [[Acetyl-CoA carboxylase]]) then attaches to the now-vacant Pan-SH group of the ACP. 

**2. The Elongation Cycle**
The growing fatty acyl chain is elongated by two carbons during each cycle through a four-step repetitive sequence,,,:

1.  **Condensation:** The two-carbon acetyl group on the Cys-SH is transferred and condenses with the three-carbon malonyl group on the ACP. A molecule of carbon dioxide (CO2) is released, driving the reaction forward thermodynamically. This forms a four-carbon beta-ketoacyl-ACP.
2.  **Reduction (First):** The beta-keto group is reduced to a hydroxyl group, forming beta-hydroxyacyl-ACP. The reducing equivalents are provided by [[NADPH]] (which is primarily sourced from the [[Hexose Monophosphate Shunt]] or malic enzyme).
3.  **Dehydration:** A molecule of water (H2O) is removed from the beta-hydroxy group, creating a double bond and forming an enoyl-ACP (specifically a trans-delta-2-enoyl-ACP).
4.  **Reduction (Second):** The double bond is reduced to form a fully saturated four-carbon butyryl-ACP. Again, NADPH serves as the electron donor.

> **Mnemonic for the FAS Cycle Steps:**
> **C**ats **R**un **D**own **R**abbits 
> (**C**ondensation, **R**eduction, **D**ehydration, **R**eduction)

**3. Repetition**
The newly formed four-carbon butyryl group is temporarily transferred from the ACP back to the Cys-SH domain. A new Malonyl-CoA binds to the freed ACP, and the **CRDR cycle** repeats. Each full turn of the cycle extends the growing hydrocarbon chain by two carbons.

**4. Termination Phase**
After seven continuous cycles, a 16-carbon fully saturated fatty acyl chain (palmitoyl-ACP) is produced. At this specific chain length, the enzyme thioesterase (deacylase) hydrolyzes the thioester bond, releasing a free molecule of palmitate (palmitic acid). In some specific tissues like the lactating mammary gland, chain termination can occur earlier to yield medium-chain fatty acids (e.g., capric acid or lauric acid).

#### Overall Stoichiometry and Energetics
To synthesize one molecule of the 16-carbon palmitate, the FAS complex requires one initial Acetyl-CoA and seven Malonyl-CoA molecules, utilizing 14 molecules of NADPH. 

The net reaction for palmitate synthesis is:
*1 Acetyl-CoA + 7 Malonyl-CoA + 14 NADPH + 14 H⁺ → 1 Palmitate + 7 CO2 + 14 NADP⁺ + 8 CoASH + 6 H2O*.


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
