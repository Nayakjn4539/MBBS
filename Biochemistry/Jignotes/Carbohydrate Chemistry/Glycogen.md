---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 172
---

# Glycogen

### Definition and Biological Significance

Glycogen is a highly branched, complex homopolysaccharide (homoglycan) composed exclusively of repeating alpha-D-glucose units. It serves as the primary storage form of carbohydrates in animals, functionally corresponding to starch in plants, and is often referred to as "animal starch." It exists as large, spherical, cytoplasmic granules (beta particles and rosettes) within the cells. 

Because it is insoluble, glycogen does not exert significant osmotic pressure, preventing cellular swelling and rupture while stockpiling a massive amount of metabolic fuel.

### Molecular Structure

The architecture of glycogen is designed for rapid mobilization and compact storage. It is structurally similar to amylopectin but is significantly more branched and compact.

*   **Linear Chains:** The main backbone and straight segments consist of alpha-D-glucose residues joined by **alpha-1,4 glycosidic linkages**.
*   **Branch Points:** Branching occurs via **alpha-1,6 glycosidic linkages**, appearing roughly every 8 to 12 glucose residues along the chain.
*   **Primer Core:** The innermost core of the molecule is anchored to a primer protein called **glycogenin**, which initiates the synthesis of the carbohydrate chain.
*   **Ends of the Molecule:** 
    *   It contains only *one reducing end* attached to glycogenin.
    *   It contains *multiple non-reducing ends*. The highly branched nature drastically increases the number of non-reducing ends, providing numerous simultaneous sites for the enzymes of [[glycogenesis]] and [[glycogenolysis]] to act, ensuring rapid glucose storage and release.

> [!warning] Diagram Alert
> structure of glycogen showing linear alpha 1,4 glycosidic linkages and branch points at alpha 1,6 glycosidic linkages with a central glycogenin core

### Tissue Distribution and Functions

While glycogen is found in modest amounts in the brain and kidneys, the primary storage sites are the liver and skeletal muscle. 

| Feature | Liver Glycogen | Muscle Glycogen |
| :--- | :--- | :--- |
| **Quantity by Tissue Weight** | High (~5-10% of liver weight) | Low (~1-2% of muscle weight) |
| **Total Body Content** | Lower (~100 grams) | Higher (~400 grams) due to total muscle mass |
| **Primary Function** | Maintains [[Blood glucose homeostasis\|blood glucose levels]], especially during early fasting stages. | Acts as a readily available source of energy for [[Mechanism of Skeletal Muscle Contraction\|muscle contraction]]. |
| **Response to Fasting** | Mobilized rapidly; almost totally depleted after 12-18 hours of fasting. | Not mobilized to maintain blood glucose; used exclusively by the muscle itself. |
| **Key Enzyme Difference** | Contains **glucose-6-phosphatase**, allowing the release of free glucose into the blood. | Lacks **glucose-6-phosphatase**; breakdown products are forced down the glycolytic pathway for local ATP generation. |

### Metabolism Overview

The metabolism of glycogen is tightly regulated by hormones such as [[insulin]], [[glucagon]], and [[epinephrine]], as well as by allosteric effectors like [[Adenosine monophosphate\|AMP]] and [[Adenosine Triphosphate|ATP]].

#### 1. Glycogen Synthesis (Glycogenesis)
*   Occurs in the cytosol during the well-fed state (high insulin/glucagon ratio).
*   **Key Substrate:** [[Glycogenesis 1|UDP-glucose]] (the activated form of glucose).
*   **Key Enzymes:**
    *   **[[Glycogen synthase]]**: Creates the alpha-1,4 glycosidic linkages (Rate-limiting enzyme; active in the dephosphorylated state).
    *   **Branching enzyme** (amylo-alpha(1->4)->alpha(1->6)-transglucosidase): Removes a terminal fragment of 6-7 residues and attaches it via an alpha-1,6 glycosidic linkage to create a branch.

#### 2. Glycogen Degradation (Glycogenolysis)
*   Occurs in the cytosol during fasting (liver) or active exercise (muscle).
*   **Key Enzymes:**
    *   **[[Glycogen phosphorylase]]**: Cleaves alpha-1,4 glycosidic linkages sequentially from the non-reducing ends, releasing glucose-1-phosphate. (Rate-limiting enzyme; requires pyridoxal phosphate as a coenzyme; active in the phosphorylated state).
    *   **[[Debranching enzyme]]**: A bifunctional enzyme with *4:4 transferase* activity (moves an oligosaccharide block to the main chain) and *amylo-alpha-1,6-glucosidase* activity (hydrolyzes the final branch-point glucose, releasing free glucose).

### Glycogen Storage Diseases (GSDs)

[[Glycogen storage diseases]] are inherited inborn errors of metabolism characterized by the deposition of an abnormal type or quantity of glycogen, or a failure to mobilize it.

| Type | Name | Deficient Enzyme | Primary Clinical Features |
| :--- | :--- | :--- | :--- |
| **Type I** | **[[Von Gierke disease]]** | **Glucose-6-phosphatase** (Type Ia) or Translocase (Type Ib) | Severe fasting [[Hypoglycemia in neonate\|hypoglycemia]], massive [[Chronic Liver Disease\|hepatomegaly]], lactic acidosis, hyperuricemia, hyperlipidemia. Kidney enlargement. |
| **Type II** | **[[Pompe disease]]** | Lysosomal **alpha-1,4-glucosidase** (Acid maltase) | Generalized accumulation in lysosomes. Massive cardiomegaly, severe hypotonia, early death from heart failure. (The only lysosomal GSD). |
| **Type III** | **Cori disease** (Limit Dextrinosis) | **Debranching enzyme** | Fasting hypoglycemia, hepatomegaly. Accumulation of abnormal glycogen with short outer branches (limit dextrin). |
| **Type IV** | **Andersen disease** (Amylopectinosis) | **Branching enzyme** | Hepatosplenomegaly, progressive [[Primary Biliary Cirrhosis\|liver cirrhosis]], failure to thrive. Accumulation of abnormal glycogen with very few branches. Usually fatal in early childhood. |
| **Type V** | **[[McArdle disease]]** | Muscle **glycogen phosphorylase** (Myophosphorylase) | Severe muscle cramps on exercise, exercise intolerance, myoglobinuria (burgundy-colored urine) after exercise. No rise in blood lactate post-exercise. |
| **Type VI** | **Hers disease** | Liver **glycogen phosphorylase** | Mild fasting hypoglycemia, hepatomegaly, mild ketosis. |
| **Type VII** | **Tarui disease** | Muscle and erythrocyte **[[phosphofructokinase]]** | Muscle cramping during exercise (similar to McArdle) accompanied by hemolytic anemia. |

**Mnemonic to remember the sequence of Glycogen Storage Diseases (Types I to VI):**
*V*ery *P*oor *C*hemistry *A*lways *M*akes *H*ard *T*ests
*   **V** = **Von Gierke disease** (Type I)
*   **P** = **Pompe disease** (Type II)
*   **C** = **Cori disease** (Type III)
*   **A** = **Andersen disease** (Type IV)
*   **M** = **McArdle disease** (Type V)
*   **H** = **Hers disease** (Type VI)
*   **T** = **Tarui disease** (Type VII)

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
