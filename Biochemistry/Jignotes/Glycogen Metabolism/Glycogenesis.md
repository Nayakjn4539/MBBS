---
status: pending
tags: []
subject: Biochemistry
topic: Glycogen Metabolism
up: 330
---
# Glycogenesis

**Definition:** The anabolic metabolic pathway for the synthesis of [[glycogen]] from [[glucose]]. 
**Site:** Occurs in the [[cytosol]] of all cells, but primarily in the liver and skeletal muscle.
**Energy Requirement:** An endergonic process that requires energy supplied by [[Adenosine Triphosphate|ATP]] and Uridine triphosphate (UTP).

> [!warning] Diagram Alert
> Flowchart of the glycogenesis pathway showing the step-by-step conversion of Glucose to Glycogen, including all intermediate substrates and enzymes

### Steps of the Pathway

**1. Phosphorylation of Glucose**
*   Glucose is phosphorylated into Glucose-6-phosphate.
*   This reaction is catalyzed by [[Glycolysis|Glucokinase]] in the liver and [[Hexokinase]] in skeletal muscle.
*   The step utilizes 1 molecule of ATP.

**2. Isomerization to Glucose-1-Phosphate**
*   Glucose-6-phosphate is reversibly isomerized to Glucose-1-phosphate.
*   Catalyzed by the enzyme Phosphoglucomutase.

**3. Formation of UDP-Glucose**
*   Glucose-1-phosphate reacts with UTP to form Uridine diphosphate glucose ([[Glycogenesis 1|UDP-glucose]]), which acts as the active glucose donor for glycogen synthesis.
*   Catalyzed by UDP-glucose pyrophosphorylase.
*   The reaction releases pyrophosphate (PPi), which is rapidly and irreversibly hydrolyzed by pyrophosphatase into two inorganic phosphates, thereby driving the reaction forward.

**4. Initiation (Requirement of a Primer)**
*   [[Glycogen synthase]], the main enzyme of the pathway, cannot initiate chain synthesis *de novo*; it requires a pre-existing primer.
*   A 37 kDa protein called Glycogenin acts as the primer.
*   Glycogenin auto-catalyzes the attachment of 7 to 8 glucose residues from UDP-glucose to its own specific tyrosine residue, forming a short $\alpha(1\rightarrow4)$ glycosidic chain.

**5. Elongation**
*   Once the primer is formed, Glycogen synthase takes over.
*   It adds glucose residues from UDP-glucose to the non-reducing ends of the growing glycogen chain via **$\alpha(1\rightarrow4)$ glycosidic bonds**.
*   This is the key rate-limiting and committed step of the pathway.

**6. Branching**
*   When the growing linear chain is at least 11 glucose residues long, the Branching enzyme (amylo $\alpha(1\rightarrow4) \rightarrow \alpha(1\rightarrow6)$ transglycosylase / glucosyl 4:6 transferase) acts.
*   It transfers a terminal segment of 6 to 8 glucose residues from the non-reducing end to a neighboring chain via an **$\alpha(1\rightarrow6)$ glycosidic bond**, creating a new branch point.
*   **Significance of Branching:** Branching increases the solubility of the glycogen molecule and creates a multitude of non-reducing ends. This vastly accelerates the rates at which glycogen can be synthesized and later degraded.

### Regulation of Glycogenesis

The pathway is strictly regulated at the Glycogen synthase step to prevent futile cycling with glycogenolysis. The enzyme exists in two interconvertible forms:
*   **Active form:** Dephosphorylated (Glycogen synthase a).
*   **Inactive form:** Phosphorylated (Glycogen synthase b).

| Regulatory Mechanism | Stimulation (Well-Fed State) | Inhibition (Fasting or Exercise State) |
| :--- | :--- | :--- |
| **Hormonal Control** | **[[Insulin]]** promotes glycogenesis. It activates Protein phosphatase-1, which dephosphorylates and *activates* Glycogen synthase. | **[[Glucagon]]** (liver) and **[[Epinephrine]]** (liver and muscle) inhibit glycogenesis. They activate cAMP-dependent Protein kinase A, which phosphorylates and *inactivates* Glycogen synthase. |
| **Allosteric Control** | **Glucose-6-phosphate** is a powerful allosteric activator. It promotes the active conformation of Glycogen synthase. | Low substrate availability and high [[Adenylyl Cyclase-cAMP System\|cAMP]] levels indirectly maintain the enzyme in its inactive state. |

### Liver vs. Muscle Glycogen

| Feature | Liver Glycogen | Muscle Glycogen |
| :--- | :--- | :--- |
| **Storage Capacity** | Up to 4–6% of the organ's weight (~75–108 g). | About 0.7–2% of the organ's weight (~245–250 g), but comprises the bulk of body stores due to larger total muscle mass. |
| **Primary Function** | Maintains blood glucose homeostasis, especially in the early fasting state. | Provides a readily available local source of glucose for ATP generation during muscle contraction. |
| **Hormonal Trigger** | Responsive to both Glucagon and Epinephrine. | Responsive only to Epinephrine (muscle cells lack glucagon receptors). |

### Clinical Significance: [[Glycogen Storage Diseases]] (GSD)

*   **GSD Type IV (Andersen's disease / Amylopectinosis):** Caused by a deficiency of the Branching enzyme. This results in the accumulation of abnormal, poorly branched glycogen (resembling amylopectin) in tissues like the liver and heart. Clinical manifestations include [[Chronic Liver Disease|hepatosplenomegaly]], progressive [[Primary Biliary Cirrhosis|liver cirrhosis]], and liver failure, often leading to death before 5 years of age.
*   **GSD Type 0:** Caused by a deficiency of Glycogen synthase in the liver. This defect in initiating glycogenesis leads to early morning [[Hypoglycemia in neonate|hypoglycemia]], [[ketosis]], and fatigue. 

### Mnemonic
To easily remember the sequence of enzymes in Glycogenesis: 
**"Good Girls Use Giant Branches"**
*   **G**lucokinase / Hexokinase
*   **G**lucomutase (Phosphoglucomutase)
*   **U**DP-glucose pyrophosphorylase
*   **G**lycogen synthase
*   **B**ranching enzyme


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
