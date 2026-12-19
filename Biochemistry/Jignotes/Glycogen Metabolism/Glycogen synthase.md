---
status: pending
tags: []
subject: Biochemistry
topic: Glycogen Metabolism
up: 331
---

# Glycogen synthase

### Overview of Glycogen Synthase

Glycogen synthase is the key rate-limiting and regulatory enzyme in [[glycogenesis]] (the synthesis of [[glycogen]]). It operates primarily in the cytosol of the liver and skeletal muscle, functioning to store excess glucose during the well-fed state. 

### Mechanism of Action
*   **Function:** Catalyzes the transfer of a glucose residue from [[Glycogenesis 1|UDP-glucose]] to the non-reducing end of a pre-existing glycogen primer.
*   **Bond Formation:** It exclusively forms **$\alpha-1,4$ glycosidic bonds** between the C1 of the incoming glucose from UDP-glucose and the C4 of the terminal glucose residue on the growing glycogen chain.
*   **Limitations:** 
    *   It **cannot** initiate glycogen synthesis *de novo*. It requires a pre-existing primer of at least eight glucose residues, which is initially synthesized by the core protein glycogenin.
    *   It **cannot** create branch points. The formation of $\alpha-1,6$ glycosidic bonds requires a separate enzyme known as the branching enzyme (amylo $\alpha(1\rightarrow4)$ to $\alpha(1\rightarrow6)$ transglycosylase).

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step addition of UDP-glucose to glycogenin followed by glycogen synthase elongation and subsequent branching by the branching enzyme

### Regulation of Glycogen Synthase

The activity of glycogen synthase is tightly regulated to ensure that glycogenesis and [[glycogenolysis]] do not occur simultaneously (preventing a futile cycle). Regulation occurs via covalent modification, hormonal control, and allosteric effectors.

#### 1. Covalent Modification (Phosphorylation/Dephosphorylation)
Like many metabolic enzymes, glycogen synthase exists in two interconvertible forms:
*   **Glycogen Synthase a (Active):** The **dephosphorylated** state.
*   **Glycogen Synthase b (Inactive):** The **phosphorylated** state.

*Mnemonic:* **P**hosphorylase is active when **P**hosphorylated. Glycogen synthase is the exact opposite! It is active when **Dephosphorylated**.

#### 2. Hormonal Regulation
Hormones dictate the phosphorylation state of the enzyme through specific signaling cascades:
*   **[[Insulin]] (Well-Fed State):** Promotes glycogenesis. Insulin activates protein phosphatase-1 (PP1), which removes phosphate groups from glycogen synthase, converting it to its active "a" form. Insulin also inhibits glycogen synthase kinase 3 (GSK3), preventing it from phosphorylating and inactivating the enzyme.
*   **[[Glucagon]] and [[Epinephrine]] (Fasting/Stress State):** Inhibit glycogenesis. These hormones elevate intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels, which activates protein kinase A (PKA). PKA directly phosphorylates glycogen synthase, converting it to its inactive "b" form.

#### 3. Allosteric Regulation
Local cellular metabolites also fine-tune the enzyme's activity:
*   **Positive Allosteric Effector:** Glucose-6-phosphate strongly activates glycogen synthase, particularly in the liver, signaling an abundance of energy and substrate. 
*   **Negative Allosteric Effector:** Glycogen exerts feedback inhibition on the enzyme. [[Adenosine Triphosphate|ATP]] also acts as an inhibitor.

### Summary of Glycogen Synthase Regulation

| Regulator Type | Activators (Promote Glycogenesis) | Inhibitors (Halt Glycogenesis) |
| :--- | :--- | :--- |
| **Hormonal** | Insulin, [[Glucocorticoids]] | Glucagon, Epinephrine |
| **Enzymatic State** | Protein phosphatase-1 (Dephosphorylates) | Protein kinase A, Glycogen synthase kinase 3 (Phosphorylates) |
| **Allosteric** | Glucose-6-phosphate | Glycogen (Feedback inhibition), ATP |

### Clinical Significance: Glycogen Storage Disease Type 0

A genetic defect or deficiency in hepatic glycogen synthase results in a rare metabolic disorder known as **Glycogen Storage Disease Type 0 (GSD Type 0)**. 

**Clinical Manifestations:**
*   **Fasting hypoglycemia:** Due to the inability to store adequate liver glycogen for mobilization between meals.
*   **[[Ketosis]] and Hyperketonemia:** The body prematurely relies on fatty acid oxidation and [[ketone bodies]] for energy during minor fasting.
*   **Early morning drowsiness and fatigue.**
*   **Absence of Hepatomegaly:** Unlike most other glycogen storage diseases, the liver does not enlarge because there is a lack of glycogen accumulation (it is actually depleted).
*   Can lead to early childhood death if severe and unmanaged.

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
