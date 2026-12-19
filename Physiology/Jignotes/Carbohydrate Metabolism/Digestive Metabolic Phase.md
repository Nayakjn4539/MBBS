---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 715
---


# Carbohydrate Metabolism: Digestive Metabolic Phase

The digestive metabolic phase (also known as the absorptive or fed state) is the period occurring roughly 2 to 3 hours after the ingestion of a meal. During this phase, the body relies primarily on absorbed nutrients from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] to fulfill its energy requirements and replenish energy stores. 

### Hormonal Regulation: The Role of Insulin
The digestive phase is orchestrally dominated by [[insulin]], the primary anabolic hormone secreted by the [[beta cells]] of the [[endocrine pancreas]]. Elevated [[Blood glucose homeostasis|blood glucose levels]] act as the primary secretagogue for insulin, shifting the body's metabolic machinery from catabolism to anabolism. 

*   **Primary Action:** Insulin promotes the cellular uptake, utilization, and storage of [[glucose]], [[free fatty acids]], and [[amino acids]].
*   **Counter-regulatory Inhibition:** Insulin actively suppresses the secretion and effects of counter-regulatory hormones like [[glucagon]], [[cortisol]], and [[catecholamines]].

> [!warning] Diagram Alert
> overview of glucose utilization and insulin signaling pathways across different tissues during the digestive phase

### Cellular Uptake of Glucose
Glucose cannot freely cross the lipid bilayer of target cells and requires specific [[glucose transporters]] (GLUTs) for facilitated diffusion. During the digestive phase, different tissues utilize distinct transporters:

1.  **Hepatocytes (Liver):** Utilize GLUT2 transporters. These are insulin-independent but have a low affinity (high Km) for glucose, ensuring glucose is only taken up when blood glucose concentrations are high.
2.  **[[Physiological Anatomy of Skeletal Muscle\|Skeletal Muscle]] and Adipocytes:** Utilize GLUT4 transporters. Insulin signaling directly triggers the exocytosis and translocation of intracellular GLUT4 storage vesicles to the [[plasma membrane]].
3.  **[[Central Nervous System]] and [[Red Cells|Erythrocytes]]:** Utilize [[Glucose Transporters\|GLUT1]] and GLUT3 transporters. These are highly sensitive, insulin-independent transporters that ensure a constant supply of glucose for vital basal metabolism.

### Key Metabolic Pathways in the Digestive Phase

During the fed state, intracellular pathways are directed toward ATP production and energy storage. 

#### 1. Glycolysis and ATP Production
Glucose is the primary fuel for almost all tissues during the digestive phase. 
*   **Phosphorylation:** Upon entry into the cell, glucose is rapidly phosphorylated to glucose-6-phosphate (G6P) to trap it intracellularly. In the liver and pancreatic beta cells, this is catalyzed by glucokinase (acting as a glucose sensor). In peripheral tissues, [[hexokinase]] performs this role.
*   **Oxidation:** Glucose-6-phosphate undergoes [[glycolysis]] to form [[pyruvate]], which enters the [[mitochondria]] and is converted to [[Acetyl-CoA carboxylase|acetyl CoA]]. 
*   **Energy Generation:** Acetyl CoA fuels the tricarboxylic acid cycle (TCA cycle) and subsequent [[Oxidative Phosphorylation|oxidative phosphorylation]] to yield [[adenosine triphosphate]] (ATP).

#### 2. Glycogenesis (Glycogen Synthesis)
Excess glucose that is not immediately required for ATP production is channeled into storage as [[glycogen]].
*   **Liver:** Insulin activates [[glycogen synthase]] and inhibits [[glycogen phosphorylase]], promoting the storage of glucose as hepatic glycogen.
*   **Muscle:** Similarly stores glucose as muscle glycogen for future localized energy use.

#### 3. De Novo Lipogenesis (Fat Synthesis)
When hepatic glycogen stores are saturated, excess carbohydrate carbons are shuttled toward the synthesis of [[fatty acids]] and [[triglycerides]].
*   **Citrate Shuttle:** Mitochondrial acetyl CoA is transferred to the cytosol as [[citrate]] and converted back to acetyl CoA by ATP-citrate lyase.
*   **Fatty Acid Synthesis:** Acetyl-CoA carboxylase converts acetyl CoA to malonyl CoA. The [[Lipogenesis|fatty acid synthase]] (FASN) complex then synthesizes long-chain fatty acids (e.g., palmitoyl CoA).
*   **Storage and Transport:** These fatty acids are esterified with glycerol-3-phosphate to form triglycerides. In the liver, they are packaged into [[very low-density lipoproteins]] (VLDLs) for transport to adipose tissue. 

> [!warning] Diagram Alert
> metabolic pathways in hepatocytes during the digestive phase showing glucose entry, glycolysis, glycogenesis, and de novo lipogenesis

### Tissue-Specific Fate of Carbohydrates

| Target Tissue | Primary Glucose Transporter | Major Metabolic Fate of Glucose in Digestive Phase |
| :--- | :--- | :--- |
| **Hepatocytes** | GLUT2 | ATP production, [[Glycogenesis]], De novo lipogenesis |
| **Skeletal Myocytes** | GLUT4 | ATP production, Glycogenesis |
| **Adipocytes** | GLUT4 | ATP production, conversion to glycerol-3-phosphate for triglyceride synthesis |
| **Erythrocytes (RBCs)** | GLUT1 | ATP production (Anaerobic glycolysis yielding lactate) |
| **Brain Tissue** | GLUT1, GLUT3 | Exclusive ATP production (Complete oxidative phosphorylation) |

### Molecular and Transcriptional Regulation by Insulin

Insulin binds to the insulin receptor (a receptor tyrosine kinase), initiating a cascade that profoundly alters gene expression to favor carbohydrate assimilation:

*   **Activation of Akt kinase:** Phosphorylation via the PI3K-Akt pathway is central to insulin's metabolic actions.
*   **Upregulation of SREBP1C:** Insulin acts as a "master switch" by activating the transcription factor SREBP1C. This enhances the gene expression of glucokinase, ATP-citrate lyase, acetyl-CoA carboxylase, and fatty acid synthase. 
*   **Inhibition of FOXO1:** Akt kinase phosphorylates and inactivates the transcription factor FOXO1. This actively represses the expression of glucose-6-phosphatase (G6Pase), effectively shutting down [[gluconeogenesis]] and preventing a futile cycle of glucose production during the fed state.

> **Mnemonic for Insulin's Anabolic Actions in the Digestive Phase:**
> Remember that **IN**sulin puts energy **IN**to storage!
> **IN**sulin makes you **FAT & BIG**:
> **F**at synthesis (Lipogenesis)
> **A**TP production (Glycolysis)
> **T**riglyceride storage
> **B**uilds proteins
> **I**nhibits breakdown (blocks gluconeogenesis/glycogenolysis)
> **G**lycogen synthesis (Glycogenesis)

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
