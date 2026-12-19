---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 133
---

### Functional versus Non-Functional Plasma Enzymes

In Clinical Enzymology, enzymes present in the blood plasma are broadly classified into two major categories based on their physiological role and origin: **Functional Plasma Enzymes** (plasma-specific) and **Non-Functional Plasma Enzymes** (plasma non-specific). Understanding the difference between these two groups is the foundation for using enzyme assays in the diagnosis and prognosis of various diseases.

> [!warning] Diagram Alert
> flowchart showing the classification of plasma enzymes into functional and non functional types with their respective cellular origins and release mechanisms

---

### 1. Functional Plasma Enzymes (Plasma-Specific Enzymes)

These are enzymes that are actively secreted into the blood and have a specific physiological role to perform within the plasma itself. 

*   **Origin:** Synthesized primarily in the liver and actively secreted into the circulation.
*   **Concentration:** Present in higher concentrations in the plasma than in most tissues.
*   **Role in Plasma:** They have a defined, active biological function within the blood (e.g., maintaining [[hemostasis]], lipid transport).
*   **Diagnostic Significance:** A *decrease* in the plasma activity of these enzymes is clinically significant. Reduced levels typically indicate impaired synthesis due to hepatocellular damage (e.g., [[Primary Biliary Cirrhosis|liver cirrhosis]], [[Acute viral Hepatitis\|viral hepatitis]]) or a genetic deficiency.

#### Key Examples
*   **Coagulation Factors:** Such as [[Direct Thrombin Inhibitors|thrombin]], Fibrinolytics, and prothrombin, which are essential for the blood clotting cascade and [[fibrinolysis]].
*   **[[Lipoprotein Lipase]] (LPL):** Involved in the clearance of [[chylomicrons]] and [[Very low density Lipoprotein|VLDL]] from the blood.
*   **Pseudocholinesterase (Butyrylcholinesterase):** Breaks down esters including certain drugs; its decreased level is a marker for organophosphorus poisoning and hepatic parenchymal disease.
*   **[[Ceruloplasmin]]:** Functions as a ferroxidase and transports copper; deficient in [[Wilson's disease]].

> **Mnemonic for Functional Enzymes:** 
> **C-L-I-P** 
> **C**oagulation factors
> **L**ipoprotein lipase
> **I**n plasma (they work here!)
> **P**seudocholinesterase

---

### 2. Non-Functional Plasma Enzymes (Plasma Non-Specific Enzymes)

These enzymes have no known physiological function in the plasma. They are intracellular enzymes that merely "spill" into the bloodstream.

*   **Origin:** Synthesized within various tissue cells (e.g., myocardium, skeletal muscle, [[Bilirubin Metabolism|hepatocytes]]).
*   **Concentration:** Present in very high concentrations in tissues and cells, but normally found in very low or trace amounts in the plasma.
*   **Role in Plasma:** None. They are just passing through the plasma for clearance and degradation after leaking from cells.
*   **Mechanism of Release:** Under normal conditions, they enter the plasma at a slow rate due to normal cell turnover (wear and tear). 
*   **Diagnostic Significance:** An *increase* in their plasma levels is highly significant. Elevated levels indicate cellular damage, [[Tissue Necrosis|necrosis]], increased membrane permeability, biliary obstruction, or abnormally high cellular proliferation (e.g., [[Xeroderma Pigmentosum#Malignancies|malignancies]]).

#### Sub-classification of Non-Functional Enzymes
1.  **Secretory Enzymes:** Derived from exocrine glands and normally function in the extracellular space (e.g., gastrointestinal tract).
    *   *Examples:* [[Pancreatic amylase|Amylase]] and [[Lipase]] (from the [[pancreas]]), [[Pepsin]], [[Trypsin]].
    *   *Clinical note:* Markedly elevated in conditions like [[acute pancreatitis]].
2.  **Constitutive Enzymes (Metabolic Enzymes):** Concerned with intracellular intermediary metabolism.
    *   *Examples:* [[Lactate dehydrogenase]] (LDH), [[Aspartate transaminase]] (AST), [[Alanine transaminase]] (ALT), [[Creatine kinase]] (CK), [[Alkaline phosphatase]] (ALP), [[Acid phosphatase]] (ACP).
    *   *Clinical note:* AST and ALT surge in [[Chronic Liver Disease|liver disease]]; CK-MB and LDH surge in [[Myocardial Infarction)\|myocardial infarction]]; ALP surges in [[Post-Hepatic Jaundice\|obstructive jaundice]] or bone diseases.

> [!warning] Diagram Alert
> illustration comparing the release of non functional enzymes from normal intact cells versus necrotic cells leaking large amounts of intracellular enzymes into the bloodstream

---

### 3. Summary Comparison

| Feature | Functional Plasma Enzymes | Non-Functional Plasma Enzymes |
| :--- | :--- | :--- |
| **Site of Action** | Blood plasma | Intracellularly or within exocrine secretions |
| **Major Source** | Liver | Various organs ([[Heart]], Liver, Skeletal muscle, Pancreas) |
| **Normal Plasma Level**| High | Very low (Trace amounts) |
| **Tissue Level** | Low | Very high |
| **Substrate Presence** | Present in the blood | Generally absent in the blood |
| **Pathological Change**| **Decreased** levels indicate disease (e.g., liver failure) | **Increased** levels indicate disease (e.g., cell necrosis, tissue injury) |
| **Examples** | Ceruloplasmin, Plasmin, Lipoprotein lipase | Alanine transaminase (ALT), Amylase, Creatine kinase |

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
