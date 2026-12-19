---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 111
---


# von Gierke Disease (Type I Glycogenosis)

## Overview and Genetics
von Gierke disease, also known as Type I glycogenosis or glycogen storage disease type I, is a classic prototype of the hepatic-hypoglycemic form of [[glycogen storage diseases]]. 
* **Inheritance:** It is inherited as an autosomal recessive disorder.
* **Core Defect:** The disease is caused by an inherited deficiency of the hepatic enzyme glucose-6-phosphatase. 

## Pathophysiology and Metabolic Consequences
The liver plays a central role in maintaining [[Blood glucose homeostasis|blood glucose levels]] by storing excess glucose as [[glycogen]] and breaking it down into free glucose when needed. 

* **Metabolic Block:** Normal glycogen degradation yields glucose-6-phosphate. The enzyme glucose-6-phosphatase is required to cleave the phosphate group, allowing free glucose to exit the [[Bilirubin Metabolism|hepatocytes]] into the bloodstream. 
* **Glycogen Accumulation:** Due to the enzyme deficiency, glucose-6-phosphate cannot be converted into free glucose. This leads to an excessive intracellular accumulation of normal-structured glycogen in the liver and kidneys.
* **Hypoglycemia:** The inability to release glucose into the circulation results in profound [[von Gierke Disease|fasting hypoglycemia]].
* **Alternative Energy Pathways:** As a compensatory mechanism for the lack of available glucose, the body shifts to fat metabolism to meet energy requirements. This massive mobilization and breakdown of lipids leads to secondary [[hyperlipoproteinemia]] and [[ketosis]].

> [!warning] Diagram Alert
> flowchart illustrating the normal hepatic glycogen metabolism pathway and highlighting the metabolic block at glucose-6-phosphatase, leading to glycogen accumulation, hypoglycemia, and the shift towards alternative fat metabolism

## Clinical Features
The clinical presentation of von Gierke disease is dominated by the effects of tissue storage and metabolic derangement:
* **Hepatomegaly:** Massive hepatic enlargement is the most prominent physical finding due to severe glycogen engorgement of the liver. 
* **[[Acute Metabolic Complications of Diabetes Mellitus#Hypoglycemia|Hypoglycemia]]:** Patients suffer from severe low blood sugar, which can present with lethargy, sweating, seizures, and irritability.
* **Metabolic Derangements:** Evidence of ketosis and elevated blood lipids (hyperlipoproteinemia) due to altered energy metabolism.

## Morphological and Laboratory Findings
### Microscopic Pathology
* The cells of the affected organs (primarily hepatocytes and renal tubular epithelium) are swollen and distended.
* **Cytoplasmic Vacuolation:** The massive glycogen deposits dissolve during routine aqueous tissue processing, leaving behind clear vacuoles in the [[cytoplasm]].

### Special Histochemical Stains
To confirm that the clear vacuoles are indeed glycogen rather than fat or water, specific histochemical stains are utilized on properly fixed tissues:
* **Periodic acid-Schiff (PAS) Stain:** Yields a bright magenta/pink color indicating the presence of carbohydrates (glycogen).
* **Best's carmine Stain:** Specifically used to confirm the presence of intracellular glycogen.
* *Note:* The accumulated material is susceptible to digestion by diastase, which differentiates it from other PAS-positive substances.

## Summary of von Gierke Disease

| Feature | Description |
| :--- | :--- |
| **Enzyme Deficiency** | Glucose-6-phosphatase |
| **Inheritance Pattern** | Autosomal recessive disorder |
| **Accumulated Substance** | Normal-structured glycogen |
| **Key Organs Affected** | Liver, kidneys |
| **Major Clinical Signs** | Hepatomegaly, severe fasting hypoglycemia |
| **Metabolic Byproducts** | Ketosis, hyperlipoproteinemia |

> **Mnemonic for von Gierke Disease:**
> **VON G**ierke = **V**ery **O**bvious **N**on-release of **G**lucose 
> **G** = **G**lucose-**6**-**P**hosphatase deficiency.
> **G** = **G**reat amount of **G**lycogen in the liver.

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
