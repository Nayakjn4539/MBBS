---
status: pending
tags: []
subject: Biochemistry
topic: Body Fluids
up: 646
---
# Peritoneal Fluid

### Definition and Pathogenesis
Ascitic fluid (from the Greek word *askos*, meaning bag or sac) refers to the pathologic fluid collection within the peritoneal cavity or [[Peritoneal Fluid|abdominal cavity]]. The clinical condition of accumulating this fluid is known as [[ascites]]. 

The formation of ascites is generally driven by alterations in [[Starling forces]], primarily involving:
*   **Increased hydrostatic pressure:** Seen in [[portal hypertension]] (e.g., due to [[Primary Biliary Cirrhosis|liver cirrhosis]]).
*   **Decreased oncotic pressure:** Seen in [[Plasma Proteins|hypoalbuminemia]] (e.g., reduced albumin synthesis in liver failure, or loss of [[albumin]] in[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]] and [[kwashiorkor]]).
*   **Increased capillary permeability:** Seen in peritoneal inflammation or malignancy.

> [!warning] Diagram Alert
> algorithm for diagnosing the cause of ascites using SAAG and PMN counts

### Ascitic Fluid Analysis (Paracentesis)
Evaluating ascitic fluid through a diagnostic paracentesis is critical for identifying the underlying etiology. The fluid is analyzed for cellular, biochemical, and microbiologic parameters.

#### 1. Cellular Analysis
Cell counts, specifically the polymorphonuclear cell count (PMN), are essential for diagnosing infections like Spontaneous Bacterial Peritonitis (SBP).

*   **White Blood Cell (WBC) Count:**
    *   *Uncomplicated ascites:* < 500 cells/mm³
    *   *Diuresis:* Can artificially elevate counts > 1000 cells/mm³
*   **Polymorphonuclear (PMN) Cell Count:**
    *   *Uncomplicated ascites:* < 250 cells/mm³
    *   *Infection (SBP):* Elevated PMN count (≥ 250 cells/mm³)
    *   *Malignant Ascites:* Increased PMNs due to dying tumor cells attracting [[Leukocyte Classification#Neutrophils|neutrophils]].
    *   *Hemorrhagic Ascites (Correction Rule):* Blood in the tap causes a false PMN elevation. **Rule:** Subtract 1 PMN for every 250 RBCs present in the sample.

#### 2. Biochemical Analysis: Serum Ascites Albumin Gradient (SAAG)
The Serum Ascites Albumin Gradient (SAAG) is the most accurate biochemical parameter to classify ascites and determine if portal hypertension is the driving cause. 

**Formula:** 
SAAG = (Serum Albumin) – (Ascitic Fluid Albumin)

| SAAG Classification | Mechanism | Associated Clinical Conditions |
| :--- | :--- | :--- |
| **High Gradient (> 1.1 g/dL)** | Indicates portal hypertension (increased hydrostatic pressure). | Liver cirrhosis, Fulminant liver failure, Cardiac ascites (e.g., [[Heart failure\|congestive heart failure]]), [[Budd-Chiari syndrome]], Portal Vein thrombosis, Sinusoidal Obstruction syndrome, [[Myxedema]], Fatty liver of pregnancy. |
| **Low Gradient (< 1.1 g/dL)** | Indicates normal portal pressure (usually due to peritoneal inflammation, malignancy, or severe hypoalbuminemia). | Peritoneal carcinomatosis, Tubercular peritonitis, Bowel obstruction, Bowel infarction, Biliary ascites, Nephrotic syndrome. |

*Mnemonic for High SAAG (>1.1) causes:* **C**irrhosis **C**auses **F**luid **B**uild-up **P**romptly 
(**C**irrhosis, **C**ardiac ascites, **F**ulminant liver failure, **B**udd-Chiari, **P**ortal vein thrombosis)

*Mnemonic for Low SAAG (<1.1) causes:* **P**lease **T**ell **N**urse **B**ob
(**P**eritoneal carcinomatosis, **T**ubercular peritonitis, **N**ephrotic syndrome, **B**owel obstruction/Biliary ascites)

#### 3. Specialized Biochemical Markers
Additional biochemical markers in the peritoneal fluid can pinpoint specific organ injuries or infections:

*   **Glucose:** 
    *   *Uncomplicated:* Levels are similar to serum glucose.
    *   *Reduced levels:* Suggests consumption by bacteria in peritoneal infection or by cells in malignancy.
*   **Lactate Dehydrogenase (LDH):** 
    *   *Uncomplicated:* Less than 50% of serum LDH.
    *   *Increased levels:* Indicates Spontaneous Bacterial Peritonitis (SBP), bowel perforation, or tumor cell destruction.
*   **Amylase:**
    *   *Uncomplicated:* ~50 U/L (or roughly 50% of serum amylase).
    *   *Significantly Increased:* Highly specific for pancreatic ascites (due to [[acute pancreatitis]] or pancreatic pseudocyst leak).
*   **Triglycerides:**
    *   *Significantly Increased (> 200 mg/dL):* Diagnostic for chylous ascites, indicating lymphatic leakage often caused by [[lymphoma]], trauma, or [[tuberculosis]].
*   **Bilirubin:**
    *   *Significantly Increased (> 6 mg/dL):* Indicates biliary ascites or upper gastrointestinal perforation leaking [[bile]] into the peritoneal cavity.
*   **Adenosine Deaminase (ADA):**
    *   *Significantly Increased:* Highly sensitive and specific marker for tubercular ascites (peritoneal tuberculosis).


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
