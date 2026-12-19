---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 237
---

# Citrate

### Formation of Citrate in the Citric Acid Cycle

Citrate is a six-carbon tricarboxylic acid and the first stable intermediate formed in the tricarboxylic acid cycle (TCA cycle or Krebs cycle). 

*   **Reaction:** The formation of citrate occurs via a **Claisen condensation** reaction between the two-carbon [[Acetyl-CoA carboxylase|acetyl-CoA]] and the four-carbon dicarboxylic acid, [[oxaloacetate]]. 
*   **Enzyme:** This step is catalyzed by the enzyme citrate synthase.
*   **Energetics:** The reaction involves the hydrolysis of the high-energy thioester bond of acetyl-CoA, making the reaction highly exergonic and essentially irreversible (with a ΔG°' near -38 kJ/mol). This strong negative free-energy change pulls the cycle forward even when intracellular concentrations of oxaloacetate are exceedingly low.

> [!warning] Diagram Alert
> Condensation of acetyl-CoA and oxaloacetate by citrate synthase to form citrate

### Fate of Citrate within the Mitochondrion

To continue through the [[Citric Acid Cycle|TCA cycle]], citrate must be repositioned for subsequent oxidative decarboxylation:
*   **Isomerization:** Citrate is isomerized to isocitrate by the enzyme aconitase. 
*   **Mechanism:** This is a two-step process involving an initial dehydration that removes a water molecule to form the transient intermediate cis-aconitate, followed immediately by rehydration (addition of a water molecule) to form isocitrate.

### The Anabolic Role of Citrate: The Citrate Shuttle

While the TCA cycle primarily functions in the catabolic oxidation of fuels, citrate also plays a massive amphibolic role (both catabolic and anabolic) by providing carbon skeletons for biosynthesis.

*   **Mitochondrial Export:** Acetyl-CoA cannot cross the inner mitochondrial membrane. When cellular energy levels are high, citrate accumulates and is exported from the mitochondrial matrix into the [[cytosol]] via the tricarboxylate transporter (translocase).
*   **Cytosolic Cleavage:** Once in the cytosol, citrate is cleaved by ATP citrate lyase to regenerate oxaloacetate and acetyl-CoA. 
*   **Biosynthetic Precursor:** The cytosolic acetyl-CoA provided by citrate cleavage is the essential starting substrate for [[Lipogenesis|fatty acid synthesis]] and [[cholesterol synthesis]].

> [!warning] Diagram Alert
> The citrate shuttle demonstrating the transport of mitochondrial citrate to the cytosol and its cleavage by ATP citrate lyase

### Role of Citrate in Metabolic Regulation

Citrate serves as a crucial allosteric effector, integrating the energy status of the cell with multiple metabolic pathways. It acts as a signaling molecule that indicates an abundance of cellular energy and biosynthetic precursors.

| Target Enzyme | Pathway | Effect of Citrate | Physiologic Rationale |
| :--- | :--- | :--- | :--- |
| **[[Phosphofructokinase\|Phosphofructokinase-1]] (PFK-1)** | [[Glycolysis]] | **Inhibits** | High citrate signals that the TCA cycle is saturated and energy requirements are met, halting the further breakdown of glucose. |
| **Acetyl-CoA carboxylase** | Fatty acid synthesis | **Activates** | High citrate promotes the polymerization of inactive dimers of acetyl-CoA carboxylase into its active polymeric form, stimulating lipogenesis. |

### Clinical and Pharmacological Relevance

*   **Enzyme Inhibition by Poisons:** The compound fluoroacetate (found in some plant toxins and rodenticides) condenses with oxaloacetate to form fluorocitrate. Fluorocitrate acts as a potent competitive inhibitor of aconitase, causing a massive accumulation of citrate and halting the TCA cycle, which is rapidly fatal to cells.

***

**Mnemonic for the Citric Acid Cycle Intermediates:**
*“**C**itrate **I**s **K**rebs' **S**tarting **S**ubstrate **F**or **M**aking **O**xaloacetate”*
(**C**itrate, **I**socitrate, α-**K**etoglutarate, **S**uccinyl-CoA, **S**uccinate, **F**umarate, **M**alate, **O**xaloacetate)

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
