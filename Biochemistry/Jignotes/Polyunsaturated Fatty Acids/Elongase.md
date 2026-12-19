---
status: pending
tags: []
subject: Biochemistry
topic: Polyunsaturated Fatty Acids
up: 447
---

# Elongase

### Fatty Acid Elongation System 

The fatty acid elongase system plays a crucial role in the modification of [[fatty acids]], particularly in the synthesis of long-chain polyunsaturated fatty acids (PUFAs). Because mammals lack the enzymatic capacity to introduce double bonds beyond carbon 9, they must obtain [[essential fatty acids]] such as linoleic acid and alpha-linolenic acid from the diet. Once ingested, these precursors are modified by alternating actions of elongase and [[desaturase]] enzymes.

#### Subcellular Location and Mechanism
*   **Primary Location:** Elongation of fatty acid chains occurs predominantly in the [[endoplasmic reticulum]] (commonly referred to as the microsomal system). Minor elongation pathways also exist within the [[mitochondria]].
*   **Carbon Donor:** The microsomal elongase system utilizes malonyl-CoA as the two-carbon donor to extend the fatty acid chain.
*   **Reducing Equivalents:** [[NADPH]] serves as the required reductant for the elongation reactions.
*   **Substrates:** The system actively elongates both saturated and unsaturated fatty acyl-CoAs (from C10 upwards). 

#### Role in Polyunsaturated Fatty Acid Synthesis
*   **Alternating Sequences:** To create longer, more complex PUFAs, essential fatty acids undergo a sequence of modifications where chain elongation and desaturation can occur in alternating order.
*   **Synthesis of Arachidonic Acid:** Linoleic acid (an omega-6 fatty acid) serves as the precursor for 20-carbon fatty acids. It undergoes desaturation and subsequent fatty acid elongation reactions to ultimately form [[arachidonic acid]] (20:4), which is a vital precursor for [[eicosanoids]] like [[prostaglandins]] and [[leukotrienes]].
*   **Synthesis of Docosahexaenoic Acid (DHA):** Alpha-linolenic acid (an omega-3 fatty acid) is modified through an extensive sequence of elongation and desaturation steps to form [[docosahexaenoic acid]] (22:6), a critical structural component particularly enriched in the brain.

> [!warning] Diagram Alert
> flowchart showing the alternating steps of the elongase and desaturase enzymes acting on linoleic acid to synthesize arachidonic acid

### Summary Table: Microsomal Elongase System

| Feature | Biochemical Detail |
| :--- | :--- |
| **Enzyme System** | Fatty acid elongase |
| **Intracellular Site** | Endoplasmic reticulum (Microsomes) |
| **Substrates** | Saturated & unsaturated Fatty acyl-CoAs |
| **Carbon Unit Donor** | Malonyl-CoA |
| **Coenzyme / Reductant** | NADPH |
| **Associated Enzyme** | Desaturase (introduces double bonds) |

*Mnemonic to remember the key requirements for the Microsomal Elongation System:*
**M-E-N** 
*   **M**alonyl-CoA (carbon donor)
*   **E**ndoplasmic Reticulum (location)
*   **N**ADPH (reducing agent)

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
