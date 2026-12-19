---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 138
---

# Aspartate transaminase

### Aspartate Transaminase (AST) / Serum Glutamate Oxaloacetate Transaminase (SGOT)

Aspartate transaminase (AST), formerly and widely known as Serum Glutamate Oxaloacetate Transaminase (SGOT), is a crucial enzyme in clinical enzymology used primarily as a biochemical marker for cardiac and hepatic injury. 

#### Biochemical Properties
*   **Reaction Catalyzed:** AST facilitates the transfer of an amino group from [[aspartic acid]] (the donor) to alpha-ketoglutarate (the recipient). This freely reversible transamination reaction yields [[glutamic acid]] and [[oxaloacetate]]. 
*   **Coenzyme Requirement:** The enzyme has an absolute requirement for pyridoxal phosphate ([[Vitamin B6]]) to function.
*   **Tissue Distribution:** AST is widely distributed in the body with the highest concentrations found in the myocardium and liver cells. It is also present in skeletal muscle, kidneys, and the [[pancreas]].
*   **Intracellular Location:** Unlike [[Alanine transaminase]] (ALT) which is primarily cytosolic, AST exists in two distinct pools: a cytosolic fraction and a mitochondrial fraction.

> [!warning] Diagram Alert
> Biochemical reaction of Aspartate Transaminase showing the reversible transfer of an amino group from aspartate to alpha-ketoglutarate forming oxaloacetate and glutamate, highlighting Pyridoxal Phosphate as the coenzyme

#### Normal Reference Values
*   **Serum Activity:** The normal serum value generally ranges between 10 to 30 U/L (or 4 to 17 IU/L / 7 to 35 Karmen units/ml depending on the laboratory reference scale).

#### Clinical Significance and Diagnostic Utility
Since AST is an intracellular enzyme, cellular necrosis or altered membrane permeability causes it to leak into the bloodstream, making it a valuable marker for tissue damage.

**1. Myocardial Infarction (MI)**
*   AST is a classic marker used in the diagnosis of acute myocardial infarction.
*   **Timeline:** Plasma AST levels begin to rise 6 to 8 hours after the onset of chest pain, reach peak values between 18 to 24 hours, and fall back to normal levels by the 4th or 5th day post-infarction.

**2. [[Chronic Liver Disease|Liver Diseases]]**
*   AST is moderately to markedly elevated in various forms of hepatocellular damage, including [[Acute viral Hepatitis|viral hepatitis]], toxic liver necrosis, and cirrhosis. 
*   However, AST is less specific to the liver than ALT. In typical acute viral hepatitis, the rise in ALT usually precedes and exceeds the rise in AST.

**3. Other Conditions**
*   Slight to moderate elevations can be observed in muscle diseases (like [[muscular dystrophy]]), physical muscle trauma, and hemolytic anemia.

#### The AST/ALT Ratio (De Ritis Ratio)
Comparing AST to ALT levels provides critical diagnostic clues, particularly in evaluating the etiology of liver disease.

| AST/ALT Ratio | Clinical Interpretation | Pathophysiological Basis |
| :--- | :--- | :--- |
| **< 1.0** | Acute hepatocellular damage (e.g., viral hepatitis) | ALT is more specific to the liver and resides in the cytosol, leaking rapidly into plasma upon injury. |
| **> 1.0** | Cirrhosis of the liver | As liver disease progresses to cirrhosis, the ratio flips, becoming greater than 1. |
| **> 2.0 (often > 3:1)** | [[Alcoholic liver disease]] | Alcohol induces a deficiency of pyridoxal phosphate (Vitamin B6). This deficiency disproportionately diminishes ALT synthesis and activity compared to AST. Consequently, AST levels remain higher than ALT, although absolute AST rarely exceeds 300 IU/L in these patients. |

> **Mnemonic for AST vs ALT Specificity:**
> *   **sGpt** (ALT) = **L** for **L**iver (More specific to Liver)
> *   **sGOT** (AST) = **O** for **O**ther organs too (Heart, Muscle)
> *   **AST** = **A**lcoholic **S**cotch **T**ransaminase (Ratio is >2 in Alcoholic Liver Disease).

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
