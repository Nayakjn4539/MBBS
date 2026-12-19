---
status: pending
tags: []
subject: Physiology
topic: Energy Storage
up: 762
---

# Glycogen Storage

### Overview of Glycogen Storage

[[Glycogen]] is a highly branched polymer of [[glucose]] that serves as the primary form of energy storage for carbohydrates in the human body. During the digestive (fed) phase, excess glucose is converted into glycogen to safely store energy without causing osmotic imbalance. The body has a finite storage capacity for glycogen, and once this capacity is reached, excess carbohydrates are diverted into de novo lipogenesis to form [[free fatty acids]] and [[triglycerides]].

The two primary sites for glycogen storage are:
1. **Hepatocytes (Liver cells)**
2. **[[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]]**

### Mechanism of Glycogen Synthesis ([[Glycogenesis]])

Glycogenesis occurs predominantly during the postprandial (digestive) phase and is an anabolic process driven heavily by the hormone [[insulin]]. 

*   **Glucose Uptake:** Glucose enters the hepatocytes and skeletal muscle cells through specific glucose transporters ([[Glucose Transporters|GLUT2]] in the liver and GLUT4 in muscle).
*   **Phosphorylation:** Once inside the cell, glucose is immediately phosphorylated to glucose-6-phosphate (G6P). In the liver, this is catalyzed by the low-affinity enzyme glucokinase, which acts as the cell's glucose sensor.
*   **Storage:** The generated glucose-6-phosphate is subsequently converted into the storage form, glycogen. 

> [!warning] Diagram Alert
> flowchart showing the intracellular conversion of glucose to glucose-6-phosphate by glucokinase and its subsequent polymerization into glycogen

### Mechanism of Glycogen Breakdown ([[Glycogenolysis]])

During the interdigestive and fasting phases, or during periods of acute stress and exercise, the body relies on glycogenolysis—the rapid catabolic breakdown of stored glycogen to maintain [[Blood glucose homeostasis|blood glucose levels]] and provide cellular energy.

The biochemical cascade for glycogenolysis is a potent amplifying mechanism:
1. Catabolic hormones bind to their respective G-protein-coupled receptors on the target cell membrane.
2. Activation of adenylyl cyclase leads to the formation of [[cyclic AMP]] (cAMP).
3. [[Adenylyl Cyclase-cAMP System|cAMP]] activates protein kinase A.
4. Protein kinase A phosphorylates and activates phosphorylase b kinase.
5. This kinase converts inactive phosphorylase b into active phosphorylase a.
6. Active phosphorylase a degrades glycogen into glucose-1-phosphate, which is rapidly converted into glucose-6-phosphate.

### Liver vs. Skeletal Muscle Glycogen

While both the liver and muscle store glycogen, their physiological roles and enzymatic profiles differ significantly.

| Feature | Hepatic Glycogen (Liver) | Muscle Glycogen (Skeletal Muscle) |
| :--- | :--- | :--- |
| **Primary Purpose** | Maintains systemic blood glucose levels during fasting. | Provides local [[Glycogen Storage\|energy production]] for muscular contraction during exercise. |
| **Key Enzyme Presence** | Expresses glucose-6-phosphatase. | Lacks glucose-6-phosphatase. |
| **End Product** | Free glucose is released into the bloodstream. | Catabolized to [[pyruvate]] and large amounts of lactate. |
| **Systemic Contribution** | Directly contributes to circulating [[Blood glucose homeostasis\|blood glucose]]. | Lactate diffuses into circulation, travels to the liver, and is oxidized back to pyruvate and converted to liver glycogen. |

*Note: The inability of skeletal muscle to release free glucose into the bloodstream is strictly due to the absence of the enzyme glucose-6-phosphatase.*

> **Mnemonic for Glycogen Storage Functions:**
> *   **LIVER**: **L**iberates **I**nto **V**eins for **E**veryone's **R**escue (Maintains blood glucose because it has glucose-6-phosphatase).
> *   **MUSCLE**: **M**y **U**se **S**trictly for **C**ontracting **L**ocal **E**nergy (Lacks the enzyme, keeps energy for itself).

### Hormonal Regulation of Glycogen Stores

The balance of energy storage and utilization is tightly regulated by the endocrine system, notably the [[insulin-glucagon ratio]] and the release of [[catecholamines]].

| Hormone | Source | Target Tissue | Effect on Glycogen | Mechanism/Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Insulin** | [[Beta cells]] of Pancreas | Liver, Muscle | **Anabolic** (Promotes glycogenesis) | Increases cellular glucose entry and stimulates glycogen synthase. Prevents futile cycling by repressing glucose-6-phosphatase. |
| **[[Glucagon]]** | [[Alpha cells]] of Pancreas | Liver | **Catabolic** (Promotes glycogenolysis) | Activates the cAMP pathway to activate phosphorylase. Exerts minimal effect on skeletal muscle. |
| **[[Epinephrine]] & [[Norepinephrine]]** | [[Adrenal medulla]] | Liver, Muscle | **Catabolic** (Promotes glycogenolysis) | Essential for "fight-or-flight". In liver, acts via beta-adrenergic receptors (cAMP) and alpha-adrenergic receptors (Ca2+ influx). In muscle, increases lactate production. |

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
