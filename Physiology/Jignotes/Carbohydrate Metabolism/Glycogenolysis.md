---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 710
---

# Glycogenolysis

### Overview of Glycogenolysis

Glycogenolysis is the catabolic process of breaking down stored [[glycogen]] into [[glucose]] (in the liver) or glucose-6-phosphate (in the muscle). This metabolic pathway is critical during the fasting phase, intense exercise, and "fight-or-flight" stress responses to ensure a continuous supply of energy. 

### Key Sites of Glycogenolysis

*   **Hepatocytes (Liver cells):** The primary purpose is to maintain and elevate [[Blood glucose homeostasis|blood glucose levels]] for use by other tissues, especially the [[central nervous system]] and [[Red Cells\|erythrocytes]], which rely heavily on glucose for energy. 
*   **[[Physiological Anatomy of Skeletal Muscle|Skeletal Muscle]]:** The primary purpose is to provide an immediate source of [[energy]] for [[Mechanism of Skeletal Muscle Contraction\|muscle contraction]]. Muscle glycogen is *not* used to maintain blood glucose.

> [!warning] Diagram Alert
> flowchart showing the breakdown of glycogen into glucose-1-phosphate and its subsequent conversion into free glucose in the liver versus lactate in the muscle

### The Intracellular Enzymatic Cascade

Glycogenolysis utilizes a powerful second messenger system that amplifies the initial hormonal signal up to a millionfold. This amplification ensures rapid mobilization of glucose. 

The step-by-step enzymatic cascade is as follows:
1.  A hormone ([[glucagon]] or [[epinephrine]]) binds to a specific membrane receptor on the target cell.
2.  Activation of the receptor triggers the formation of cyclic adenosine monophosphate ([[Adenylyl Cyclase-cAMP System|cAMP]]).
3.  cAMP activates a protein kinase regulator protein.
4.  This in turn activates [[protein kinase]] (specifically Protein Kinase A).
5.  Active protein kinase subsequently activates phosphorylase b kinase.
6.  Phosphorylase b kinase converts the inactive phosphorylase b into the active phosphorylase a.
7.  Active phosphorylase a promotes the cleavage of glycogen polymers into glucose-1-phosphate.
8.  Glucose-1-phosphate is converted into glucose-6-phosphate.
9.  In the liver, glucose-6-phosphatase dephosphorylates the molecule, allowing free glucose to be released into the blood.

**Mnemonic to remember the Cascade:**
*To remember the sequence of activation:* **C**an **P**roteins **P**lease **P**roduce **G**lucose?
*   **C**AMP
*   **P**rotein Kinase A
*   **P**hosphorylase kinase
*   **P**hosphorylase (active form)
*   **G**lucose-1-phosphate

### Hormonal Regulation of Glycogenolysis

Multiple hormones tightly regulate this pathway, either stimulating it during times of need or inhibiting it during states of abundance.

*   **Glucagon:** Secreted by the [[alpha cells]] of the [[pancreas]] during hypoglycemia or fasting. It acts primarily on the liver via the adenylyl cyclase-cAMP pathway to rapidly induce hepatic glycogenolysis. It has *no* effect on skeletal muscle.
*   **Epinephrine and [[Norepinephrine]]:** Released from the [[adrenal medulla]] and [[Autonomic Nervous System|sympathetic nervous system]] during stress or exercise. 
    *   In the liver, they stimulate glycogenolysis via both **beta-2 adrenergic receptors** (which increase cAMP) and **alpha-1 adrenergic receptors** (which increase intracellular [[calcium]]).
    *   In skeletal muscle, epinephrine stimulates glycogenolysis exclusively via **beta-2 adrenergic receptors**.
*   **[[Insulin]]:** Secreted by the [[beta cells]] of the pancreas during the digestive phase (fed state). It is a potent *inhibitor* of glycogenolysis, counteracting glucagon and promoting glycogen synthesis instead.

### Liver vs. Skeletal Muscle Glycogenolysis

The fate of the broken-down glycogen differs dramatically based on the presence of a single crucial enzyme: **glucose-6-phosphatase**.

| Feature | Hepatic Glycogenolysis | Muscle Glycogenolysis |
| :--- | :--- | :--- |
| **Primary Goal** | Maintain blood glucose levels | Provide ATP for muscle contraction |
| **Stimulated By** | Glucagon, Epinephrine | Epinephrine, Intracellular Calcium |
| **Key Differentiating Enzyme** | **Present:** Glucose-6-phosphatase | **Absent:** Lacks Glucose-6-phosphatase |
| **End Product** | Free glucose | [[Pyruvate]] and Lactate |
| **Release into Blood** | Yes, as free glucose | No free glucose; lactate diffuses into circulation |

### Clinical & Applied Physiology

*   **Lactate Production:** Because skeletal muscle lacks glucose-6-phosphatase, the glucose-6-phosphate generated from glycogen must proceed through [[glycolysis]]. Large amounts of pyruvate are formed, which are then reduced to lactate. The lactate diffuses out of the muscle into the systemic circulation, where it can travel back to the liver to be converted back to glucose via [[gluconeogenesis]] (the [[Cori cycle]]).
*   **[[Glycogen Storage Diseases]]:** Deficiencies in the enzymes regulating glycogenolysis (like glucose-6-phosphatase in [[von Gierke Disease|Von Gierke's disease]] or muscle phosphorylase in McArdle's disease) result in an inability to mobilize stored glycogen, leading to severe [[Hypoglycemia in neonate\|hypoglycemia]], hepatomegaly, or exercise intolerance/muscle cramping.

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
