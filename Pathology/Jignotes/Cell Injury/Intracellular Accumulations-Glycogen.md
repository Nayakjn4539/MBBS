---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 30
---

# Intracellular Accumulations-Glycogen

# Intracellular Accumulations: Glycogen

[[Glycogen]] is a readily available storage form of [[glucose]] normally present in the cytoplasm of healthy cells. Under pathological conditions involving abnormalities in either glucose metabolism or glycogen metabolism, excessive intracellular accumulation of glycogen occurs, leading to cellular injury and organ dysfunction.

### Major Pathological Conditions

#### 1. [[Diabetes Mellitus]]
In this primary disorder of glucose metabolism, normal cellular uptake of glucose is impaired, leading to excessive intracellular glycogen deposits.
*   **Sites of Accumulation**: 
    *   Epithelium of the distal portion of the [[proximal convoluted tubule]]
    *   Descending loop of Henle
    *   Hepatocytes
    *   [[Beta cells]] of pancreatic islets
    *   Cardiac muscle cells

#### 2. [[Glycogen Storage Diseases]] (Glycogenoses)
These are rare genetic disorders characterized by a defective metabolism of glycogen, caused by specific inherited enzyme deficiencies. They are divided into three major pathophysiological subgroups:
*   **Hepatic forms**: Characterized by hepatic enlargement and [[Hypoglycemia in neonate|hypoglycemia]]. 
    *   *Example*: [[Von Gierke disease]] (Type I glycogenosis) caused by a deficiency of glucose-6-phosphatase.
*   **Myopathic forms**: Characterized by muscle weakness and cramps after exercise.
    *   *Example*: [[McArdle disease]] (Type V glycogenosis) caused by a deficiency of muscle phosphorylase.
*   **Systemic forms**: All organs are affected, but heart involvement is usually predominant.
    *   *Example*: [[Pompe disease]] (Type II glycogenosis) caused by a lack of lysosomal acid alpha-glucosidase. Manifests with massive cardiomegaly where myocardial fibers are packed with glycogen.

### Morphology and Microscopic Features

*   **Gross Appearance**: Organs heavily laden with glycogen (like the liver in von Gierke disease) become massively enlarged and pale.
*   **Light Microscopy**: Because glycogen dissolves in standard aqueous fixatives (like formalin), the accumulated masses appear as **clear vacuoles** within the cytoplasm.
*   **Tissue Fixation**: To properly preserve glycogen for histologic evaluation, tissues must be fixed in **absolute alcohol**.

> [!warning] Diagram Alert
> flowchart showing normal glycogen metabolism pathways highlighting the specific enzyme blocks in von gierke, pompe, and mcardle diseases

### Histochemistry and Special Stains

To confirm that the clear vacuoles observed on H&E stains are indeed glycogen and not lipids or water, special histochemical techniques are employed.

| Special Stain / Technique | Mechanism and Target | Interpretation / Color |
| :--- | :--- | :--- |
| **Periodic acid-Schiff (PAS)** | Oxidizes carbohydrates to aldehydes, reacting with the Schiff reagent | **Magenta** (Rose-to-violet) |
| **Best carmine stain** | Highly specific affinity for glycogen molecules | **Rose-to-violet** |
| **Diastase digestion test** | Diastase (amylase) enzyme hydrolyzes glycogen. Used on a parallel tissue section alongside PAS | **Loss of staining** (Diastase sensitive) confirms glycogen |

> **Diagnostic Pearl**: The diastase digestion test is critical for validation. If a cell stains PAS-positive but the stain disappears after applying diastase, the substance is definitely glycogen. If it remains PAS-positive after diastase (diastase-resistant), the substance is likely another carbohydrate-containing molecule, such as mucin.

### Funny & Easy-to-Remember Mnemonics

**1. For Glycogen Histology/Staining:**
Remember **"PABlo D. loves Glycogen"**
*   **P** = **P**AS stain (Magenta/Rose-violet)
*   **A** = **A**bsolute alcohol (Required for tissue fixation)
*   **B** = **B**est's carmine stain
*   **D** = **D**iastase sensitive

**2. For Major Glycogen Storage Diseases (Types I, II, III, V):**
**"V ery P oor C arbohydrate M etabolism"**
*   **V** = **V**on Gierke disease (Type I - Liver)
*   **P** = **P**ompe disease (Type II - Heart)
*   **C** = **C**ori disease (Type III)
*   **M** = **M**cArdle disease (Type V - Muscle)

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
