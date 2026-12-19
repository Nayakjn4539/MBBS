---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 137
---

# Alanine transaminase

### **Alanine Transaminase (ALT)**

**Alanine transaminase** (ALT) is a key enzyme belonging to the class of transferases (specifically aminotransferases). It is a critical biomarker in **clinical enzymology**, extensively used to evaluate hepatocellular damage and overall liver function.

#### **Biochemical Role and Reaction**
*   **Former Name**: Serum Glutamate Pyruvate Transaminase (SGPT).
*   **Coenzyme Requirement**: Like all transaminases, ALT strictly requires **pyridoxal phosphate** (the active form of [[Vitamin B6]]) to function.
*   **Catalytic Action**: ALT catalyzes the reversible transfer of an amino group from [[alanine]] to alpha-ketoglutarate, resulting in the formation of [[pyruvate]] and glutamate.

> [!warning] Diagram Alert
> flowchart showing the transamination reaction catalyzed by alanine transaminase converting alanine and alpha ketoglutarate to pyruvate and glutamate

#### **Tissue Distribution**
*   **Primary Location**: The highest concentration of ALT is found in the **[[cytosol]]** of [[Bilirubin Metabolism|hepatocytes]] (liver cells).
*   **Secondary Locations**: Present in much smaller quantities in the kidneys, [[heart]], and skeletal muscle. 
*   *Clinical Implication*: Because of its concentrated presence in the liver, ALT is a highly **specific marker for liver injury**. 

#### **Normal Reference Values**
*   **Adult Males**: 13–35 U/L (or roughly up to 40 U/L depending on lab standards).
*   **Adult Females**: 10–30 U/L.

---

### **Clinical Significance of ALT Elevations**

The level of ALT in the [[Blood|blood plasma]] serves as a highly sensitive indicator of liver pathology. The magnitude of enzyme elevation often correlates with the type and extent of the tissue damage.

**1. Marked Elevation (> 10-100 times normal; 300 to >1000 U/L)**
*   **[[Acute viral hepatitis]]**: ALT levels spike significantly and can rise several days before the clinical onset of [[jaundice]].
*   **Toxic hepatitis**: Exposure to hepatotoxins like carbon tetrachloride or [[mushroom poisoning]] (e.g., Amanita phalloides).
*   **Paracetamol toxicity** (Acetaminophen overdose): Causes massive and rapid hepatic necrosis.
*   **Ischemic hepatitis** ("Shock liver"): Due to prolonged [[hypoxia]] to the liver.

**2. Moderate Elevation (50 - 300 U/L)**
*   **[[Chronic liver disease]]**: Such as chronic hepatitis C.
*   **[[Autoimmune hepatitis]]**.
*   **[[Wilson's disease]]**.
*   **Non-alcoholic steatohepatitis** (NASH).

**3. Minor Elevation (< 100 U/L)**
*   **[[Fatty liver]]** and obesity. *(Note: Even a 1% loss of body weight can reduce ALT values by approximately 8%)*.
*   Certain medications (e.g., statins, anticonvulsants).

---

### **The De Ritis Ratio (AST/ALT Ratio)**

While both [[Aspartate transaminase]] (AST) and ALT are elevated in liver diseases, their ratio provides crucial diagnostic clues. 

| Condition | AST/ALT Ratio | Diagnostic Interpretation |
| :--- | :--- | :--- |
| **Most Hepatocellular Damage** | **< 1.0** | ALT is more specific to the liver and resides strictly in the cytosol, so it leaks out faster and in higher concentrations during acute conditions like [[Acute viral Hepatitis\|viral hepatitis]]. |
| **[[Chronic Liver Disease\|Cirrhosis]]** | **> 1.0** | As liver disease progresses and tissue fibrosis sets in, the ratio may flip, becoming greater than 1. |
| **[[Alcoholic Liver Disease]]** | **> 2.0** | Highly suggestive of alcoholic hepatitis or alcoholic cirrhosis. |

**Why is the ratio > 2.0 in Alcoholic Liver Disease?**
1.  **Pyridoxal phosphate deficiency**: Alcoholics are frequently deficient in Vitamin B6. Because ALT is more strictly dependent on pyridoxal phosphate than AST, ALT activity is disproportionately suppressed. 
2.  **Mitochondrial damage**: Alcohol toxicity directly damages mitochondria, releasing the mitochondrial isoenzyme of AST into the blood, driving the AST levels much higher.

---

### **Mnemonics for Transaminases**

**1. Remembering Enzyme Specificity:**
*   **A"L"T** = **L**iver (ALT is highly specific to the liver).
*   **A"S"T** = **S**ystemic (AST is found systemically: heart, skeletal muscle, red blood cells).

**2. Remembering the AST/ALT Ratio in Alcoholics:**
*   **"A Scotch or Two"** = **AST > ALT** by **2** (In alcoholic liver disease, the ratio is greater than 2).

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
