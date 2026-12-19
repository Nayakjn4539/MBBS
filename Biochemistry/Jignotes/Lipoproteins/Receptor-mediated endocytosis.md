---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 404
---

# Receptor-mediated endocytosis

### Receptor-Mediated Endocytosis of LDL

The uptake of [[Low Density Lipoprotein|Low-Density Lipoprotein]] (LDL) from the systemic circulation into peripheral and hepatic cells is a highly specific, strictly regulated process known as receptor-mediated endocytosis. This process guarantees that tissues receive adequate [[cholesterol]] for membrane synthesis and steroid hormone production while preventing toxic intracellular accumulation.

> [!warning] Diagram Alert
> pathway of receptor-mediated endocytosis of LDL showing binding to clathrin coated pits, endosome formation, receptor recycling, and lysosomal degradation

#### 1. Components of the LDL Uptake System
*   **The Ligand:** The Low-Density Lipoprotein particle contains a highly hydrophobic core of cholesteryl esters and [[triacylglycerols]], surrounded by a shell of [[phospholipids]] and unesterified cholesterol. The sole apolipoprotein present on the LDL particle is [[Apolipoproteins|Apolipoprotein B-100]] (Apo B-100), which acts as the crucial recognition ligand.
*   **The Receptor:** The [[High Density Lipoprotein\|LDL receptor]] (also known as the Apo B-100/Apo E receptor) is a negatively charged transmembrane glycoprotein. It specifically recognizes and binds to Apolipoprotein B-100 on LDL particles (as well as Apolipoprotein E on chylomicron remnants and Intermediate-Density Lipoprotein). 
*   **The Membrane Target:** LDL receptors are not randomly distributed; they cluster in specialized invaginations of the [[plasma membrane]] known as clathrin-coated pits.

#### 2. Sequential Steps of Endocytosis and Degradation
The cellular uptake and processing of LDL occur via a well-defined sequence of intracellular events:
1.  **Binding:** The Apolipoprotein B-100 on the LDL particle binds with high affinity to the LDL receptor located in the clathrin-coated pits.
2.  **Internalization:** Following receptor binding, the plasma membrane invaginates and pinches off, bringing the receptor-ligand complex into the cytosol enclosed within a clathrin-coated vesicle.
3.  **Uncoating and Endosome Formation:** The vesicle rapidly loses its clathrin coat. Multiple uncoated vesicles fuse together to form larger, smooth-walled structures called endosomes.
4.  **Receptor Separation and Recycling:** The pH within the [[Receptor-mediated endocytosis|endosome]] rapidly falls (to approximately 5.0) due to the action of an ATP-dependent proton pump. This acidic environment triggers a conformational change that causes the LDL particle to separate from the LDL receptor. The free receptors migrate to one side of the endosome, bud off in small transport vesicles, and are recycled back to the plasma membrane to bind more LDL.
5.  **Lysosomal Degradation:** The remaining endosomal vesicle, which contains the free LDL particles, fuses with a lysosome. Inside, lysosomal acid hydrolases break down the particle. Proteases degrade Apolipoprotein B-100 into free [[amino acids]], while cholesteryl esterase hydrolyzes cholesteryl esters to release free cholesterol and [[fatty acids]] into the cytosol.

#### 3. Intracellular Regulation of Cholesterol Homeostasis
To prevent toxic cellular overload, the free cholesterol released from the lysosome strictly governs its own synthesis and uptake. 

*   **Suppression of de novo Synthesis:** Free cholesterol acts as a feedback inhibitor of [[HMG-CoA reductase]], the rate-limiting enzyme in cholesterol biosynthesis, and suppresses the transcription of its gene. 
*   **Down-regulation of LDL Receptors:** High intracellular cholesterol inhibits the transcription of the LDL receptor gene via the [[SREBP pathway]] (Sterol Regulatory Element-Binding Protein), thereby limiting further uptake of plasma LDL.
*   **Stimulation of Storage:** Excess free cholesterol activates the enzyme ACAT (Acyl-CoA:cholesterol acyltransferase), which esterifies free cholesterol with a fatty acid (usually forming cholesteryl oleate) for safe storage as cytosolic lipid droplets.

> **Mnemonic for Intracellular Cholesterol Regulation:**
> High cholesterol makes the cell say **H.A.L.T.**!
> **H**MG-CoA reductase goes down (decreased synthesis).
> **A**CAT goes up (increased storage).
> **L**DL receptors go down (decreased uptake).
> **T**ranscription via SREBP is suppressed.

#### 4. Clinical Correlates and Pathologies

| Disorder / Entity | Biochemical Defect | Clinical Consequence |
| :--- | :--- | :--- |
| **[[Familial Hypercholesterolemia]] (Type IIa)** | Loss-of-function mutation in the LDL receptor gene (or defective Apolipoprotein B-100). Impairs receptor-mediated endocytosis. | Severe elevation of plasma LDL-C, premature [[Atherosclerosis]], and development of tendon xanthomas. |
| **PCSK9 Overactivity** | PCSK9 is a protease that binds the LDL receptor and targets it for lysosomal degradation, preventing recycling. | Increased receptor destruction limits LDL clearance from the blood. PCSK9 inhibitors are highly effective hypolipidemic drugs. |
| **Wolman Disease** | Rare autosomal-recessive deficiency of lysosomal cholesteryl esterase (acid lipase). | Massive accumulation of cholesteryl esters inside lysosomes, leading to fatality in early life. |
| **Niemann-Pick Disease Type C** | Defect in the transport proteins required to move free cholesterol out of the lysosome. | Intracellular lipid accumulation causing severe neurodegeneration. |
| **Macrophage Scavenger Receptors (SR-A)** | These receptors on macrophages take up **oxidized LDL** but are *not* down-regulated by high intracellular cholesterol. | Continuous, unregulated lipid uptake transforms macrophages into foam cells, driving the formation of atherosclerotic plaques. |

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
