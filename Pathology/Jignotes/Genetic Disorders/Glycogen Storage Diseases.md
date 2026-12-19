---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 110
---

# Glycogen Storage Diseases

### Glycogen Storage Diseases (Glycogenoses)

Glycogen storage diseases (glycogenoses) are a group of hereditary metabolic disorders characterized by a genetic deficiency of one of the specific enzymes involved in the synthesis or sequential degradation of [[glycogen]]. Depending on the normal tissue distribution of the deficient enzyme, the abnormal storage of glycogen may be limited to a few tissues or may be systemic. 

#### Normal Glycogen Metabolism
Understanding the specific enzyme defects requires knowledge of normal glycogen metabolism:
*   **Synthesis**: [[Glucose]] is converted to glucose-6-phosphate by the action of [[hexokinase]] (or glucokinase). A phosphoglucomutase transforms it to glucose-1-phosphate, which is then converted to uridine diphosphoglucose. A large, highly branched polymer is built containing up to 10,000 glucose molecules linked by α-1,4-glucoside bonds.
*   **Cytoplasmic Degradation**: Distinct phosphorylases in the liver and muscle split glucose-1-phosphate from glycogen until about four glucose residues remain on each branch, leaving a branched oligosaccharide called limit dextrin. This is further degraded by the [[debranching enzyme]].
*   **Lysosomal Degradation**: Glycogen is also degraded within [[lysosomes]] by the enzyme acid alpha-glucosidase. If this enzyme is deficient, glycogen trapped within lysosomes cannot be accessed by cytoplasmic phosphorylases.

> [!warning] Diagram Alert
> Flowchart demonstrating the normal pathways of glycogen synthesis and degradation, highlighting the sites of action of glucose-6-phosphatase, acid alpha-glucosidase, and muscle phosphorylase

#### Pathophysiologic Classification

Based on the pathophysiologic mechanisms, glycogen storage diseases are divided into three major subgroups:

**1. Hepatic Forms**
The liver is the key organ responsible for regulating blood glucose levels. It contains enzymes that synthesize glycogen for storage and break it down into free glucose for release into the blood. 
*   **Pathophysiology**: An inherited deficiency of hepatic enzymes involved in glycogen degradation leads to the accumulation of glycogen in the liver and a concurrent reduction in blood glucose concentrations ([[Hypoglycemia in neonate|hypoglycemia]]). Fat is metabolized for energy, leading to [[hyperlipoproteinemia]] and [[ketosis]].
*   **Clinical Presentation**: Dominated by [[Chronic Liver Disease|hepatomegaly]] (hepatic enlargement) and hypoglycemia.
*   **Examples**: 
    *   **[[von Gierke disease]] (Type I glycogenosis)**: Caused by a deficiency of the enzyme glucose-6-phosphatase.
    *   Deficiencies of liver phosphorylase and debranching enzyme.

**2. Myopathic Forms**
In striated muscle, glycogen acts as a readily available source of energy for contraction via [[glycolysis]].
*   **Pathophysiology**: When enzymes fueling the glycolytic pathway are defective, glycogen accumulates abnormally in the muscles.
*   **Clinical Presentation**: Typically presents with muscle weakness and muscle cramps following exercise. Characteristically, there is a failure of exercise to induce an elevation in blood lactate levels due to the block in glycolysis.
*   **Example**: 
    *   **[[McArdle disease]] (Type V glycogenosis)**: Caused by a deficiency of muscle phosphorylase.

**3. Miscellaneous/Systemic Forms**
These forms involve mechanisms distinct from typical hepatic or myopathic defects, often causing widespread or atypical deposition.
*   **[[Pompe disease]] (Type II glycogenosis)**: Characterized by a lack of lysosomal acid alpha-glucosidase. While all organs are affected, [[heart]] involvement is predominant, leading to massive cardiomegaly with myocardial fibers appearing packed full of glycogen appearing as clear spaces.
*   **Type IV Glycogenosis**: Characterized by the deposition of abnormal metabolites of glycogen in the brain, heart, liver, and skeletal muscles.

#### Summary of Key Glycogenoses

| Disease Type | Deficient Enzyme | Major Affected Organ(s) | Key Clinical Features |
| :--- | :--- | :--- | :--- |
| **von Gierke disease (Type I)** | Glucose-6-phosphatase | Liver, [[Kidney]] | Severe fasting hypoglycemia, hepatomegaly, hyperlipoproteinemia, ketosis |
| **Pompe disease (Type II)** | Lysosomal acid alpha-glucosidase | Heart, systemic | Cardiomegaly, hypotonia, early death |
| **McArdle disease (Type V)** | Muscle phosphorylase | [[Physiological Anatomy of Skeletal Muscle\|Skeletal muscle]] | Muscle cramps with exercise, no rise in blood lactate after exercise |

> **Mnemonic for Key Glycogen Storage Diseases:**
> **V**ery **P**oor **M**etabolism
> *   **V** = **V**on Gierke (Type I) -> affects Liver (glucose-6-phosphatase)
> *   **P** = **P**ompe (Type II) -> affects Pump/Heart (lysosomal alpha-glucosidase)
> *   **M** = **M**cArdle (Type V) -> affects Muscle (muscle phosphorylase)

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
