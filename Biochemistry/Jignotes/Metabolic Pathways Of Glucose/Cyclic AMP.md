---
status: pending
tags: []
subject: Biochemistry
topic: Metabolic Pathways Of Glucose
up: 322
---

# Cyclic AMP

### Cyclic AMP in Glucose Metabolism

**Cyclic AMP (cAMP)** is a critical intracellular second messenger that mediates the effects of fasting-state and stress hormones—specifically [[glucagon]] and [[epinephrine]]—on [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]]. By translating extracellular hormonal signals into widespread intracellular metabolic shifts, cAMP ensures that [[Blood glucose homeostasis|blood glucose]] levels are maintained during periods of fasting or elevated energy demand.

#### The cAMP Signaling Cascade
The generation and action of cyclic AMP follow a highly amplified, multi-step signal transduction pathway:
1. **Receptor Binding:** Glucagon (in the liver) or epinephrine (in liver and muscle) binds to its specific [[G Proteins|G-protein coupled receptor]] (GPCR) on the cell membrane.
2. **Activation of Adenylate Cyclase:** The receptor activates a stimulatory G-protein, which in turn activates the membrane-bound enzyme adenylate cyclase.
3. **cAMP Synthesis:** Active adenylate cyclase catalyzes the conversion of intracellular [[Adenosine Triphosphate|ATP]] into cyclic AMP.
4. **Protein Kinase A (PKA) Activation:** cyclic AMP binds to the regulatory subunits of protein kinase A (cAMP-dependent protein kinase), releasing and activating its catalytic subunits.
5. **Enzyme Phosphorylation:** Active protein kinase A phosphorylates specific serine and threonine residues on key regulatory enzymes in various metabolic pathways, altering their activity (either activating or inactivating them).

> [!warning] Diagram Alert
> Flowchart demonstrating the cAMP cascade from Glucagon/Epinephrine binding at the GPCR, leading to Adenylate Cyclase activation, cAMP production, PKA activation, and subsequent enzyme phosphorylation

#### Metabolic Effects of cAMP on Glucose Pathways
The primary goal of the cAMP cascade is to mobilize stored glucose and generate new glucose while halting glucose storage and consumption in the liver. 

**1. Regulation of Glycogen Metabolism**
*   **Stimulation of [[Glycogenolysis]]:** Protein kinase A phosphorylates and activates [[phosphorylase kinase]]. This active kinase then phosphorylates glycogen phosphorylase b (inactive) into glycogen phosphorylase a (active), rapidly breaking down [[glycogen]] into glucose 1-phosphate.
*   **Inhibition of [[Glycogenesis]]:** Simultaneously, protein kinase A phosphorylates [[glycogen synthase]], converting it from its active (dephosphorylated) form to its inactive (phosphorylated) form.

**2. Regulation of Glycolysis and Gluconeogenesis**
*   **Inhibition of [[Glycolysis]] (in Liver):** Protein kinase A phosphorylates the hepatic isozyme of pyruvate kinase, inactivating it. This blocks the conversion of phosphoenolpyruvate to [[pyruvate]], halting glycolysis and diverting substrates toward [[gluconeogenesis]]. 
*   **Stimulation of Gluconeogenesis:** Protein kinase A phosphorylates the bifunctional enzyme PFK-2/FBPase-2. This inactivates its kinase activity and activates its phosphatase activity, causing a drop in intracellular fructose 2,6-bisphosphate levels. Since fructose 2,6-bisphosphate is the most potent allosteric activator of phosphofructokinase-1 and an inhibitor of fructose 1,6-bisphosphatase, its depletion strongly inhibits glycolysis and drives gluconeogenesis forward. 

#### Transcriptional Regulation by cAMP
In addition to rapid covalent modification of enzymes, cAMP exerts long-term effects on gene expression. 
*   Active protein kinase A translocates to the nucleus and phosphorylates the cAMP-response element binding protein (CREB).
*   Phosphorylated CREB binds to the cAMP-response element (CRE) on DNA, stimulating the transcription of key gluconeogenic genes, notably [[phosphoenolpyruvate carboxykinase]] (PEPCK).

#### Signal Termination and the Role of Insulin
The effects of cAMP must be rapidly terminated when the fasting or stress state ends (i.e., in the well-fed state):
*   **Degradation of cAMP:** The enzyme phosphodiesterase hydrolyzes cyclic AMP into inactive 5'AMP, effectively shutting off the activation of protein kinase A.
*   **Dephosphorylation:** [[Insulin]] activates protein phosphatase enzymes (such as protein phosphatase 1), which strip the phosphate groups off the enzymes that PKA previously phosphorylated, returning them to their baseline states. Insulin also strongly stimulates phosphodiesterase activity, directly destroying cAMP.

#### Summary of Enzyme States Regulated by cAMP

| Target Enzyme | Associated Metabolic Pathway | Activity in High cAMP State (Phosphorylated) | Activity in Low cAMP State (Dephosphorylated) |
| :--- | :--- | :--- | :--- |
| **[[Glycogen Phosphorylase]]** | Glycogenolysis | **Active** (Stimulates breakdown) | **Inactive** |
| **Glycogen Synthase** | Glycogenesis | **Inactive** (Halts synthesis) | **Active** |
| **Pyruvate Kinase (Hepatic)**| Glycolysis | **Inactive** (Halts glycolysis) | **Active** |
| **PFK-2/FBPase-2** | Glycolysis / Gluconeogenesis | **FBPase-2 Active** (Promotes Gluconeogenesis) | **PFK-2 Active** (Promotes Glycolysis) |
| **Phosphorylase Kinase** | Glycogenolysis | **Active** | **Inactive** |

> **Mnemonic:** 
> To remember what high cAMP levels do in the liver, remember that **cAMP says "GO!" to Glucose Output:**
> **G**lycogenolysis is **ON**
> **G**luconeogenesis is **ON**
> *Conversely, it turns the building/burning pathways OFF (Glycolysis OFF, Glycogenesis OFF).*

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
