---
status: pending
tags: []
subject: Physiology
topic: Pancreatic Secretion
up: 642
---
# Pancreatic Function Tests

Pancreatic function tests are a combination of biochemical, physiological, and radiodiagnostic investigations utilized to evaluate the [[exocrine pancreas]]. These tests primarily assess the digestion and absorption of nutrients to diagnose pancreatic deficiencies associated with conditions such as [[acute pancreatitis]], [[chronic pancreatitis]], and [[cystic fibrosis]].

#### Basic Parameters of Pancreatic Secretion Analyzed
Before specific testing, the physical and chemical characteristics of the [[pancreatic juice]] are often evaluated. 

| Parameter | Normal Value / Characteristic |
| :--- | :--- |
| **Volume** | Maximum 3 L / day |
| **pH** | 8.0 – 8.3 (Highly Alkaline) |
| **Specific Gravity** | 1.007 – 1.042 |
| **Key Electrolyte** | [[Bicarbonate Buffer\|Bicarbonate]] (High concentration) |
| **Key Enzymes Assessed** | [[Trypsin]], [[Pancreatic amylase\|Amylase]], [[Lipase]] (Measured in serum and feces) |
| **Physical Traits** | Color and Odor |

#### Classification of Pancreatic Function Tests
To thoroughly evaluate [[Pancreatic Function Tests|exocrine pancreatic function]], tests are broadly classified into two main categories:
1. **Invasive Tests**: Require intubation or endoscopic procedures to collect and analyze pancreatic secretion directly from the [[Parts of GI System|duodenum]] or pancreatic duct. 
2. **Non-invasive Tests**: Indirectly assess pancreatic function by measuring pancreatic enzymes in the blood or evaluating the products of digestion in the feces or urine.

---

#### Important Pancreatic Function Tests

**1. Serum Amylase Estimation**
*   **Normal Level:** 60 – 120 units/L.
*   **Physiological Basis:** Amylase is a key pancreatic enzyme responsible for carbohydrate digestion. 
*   **Clinical Significance:** In cases of acute pancreatitis, the destruction and inflammation of pancreatic acinar cells cause serum amylase concentrations to rise significantly. This rapid elevation is a hallmark marker to differentiate pancreatitis from other conditions presenting as an acute abdomen.

**2. [[Schilling Test]]**
*   **Purpose:** Primarily known for evaluating [[Vitamin B12]] absorption, it is also a functional marker for pancreatic sufficiency.
*   **Physiological Basis:** The pancreatic proteolytic enzyme Trypsin is absolutely required to cleave dietary proteins and help bind Vitamin B12 to intrinsic factor. Once bound to intrinsic factor, the complex can be properly reabsorbed in the terminal ileum.
*   **Clinical Significance:** [[Vitamin B12 deficiency]] is notably seen in chronic pancreatitis due to the lack of adequate Trypsin secretion, making the Schilling test a valuable indirect measure of pancreatic enzyme activity.

**3. Endoscopic Retrograde Cholangiopancreatography (ERCP)**
*   **Procedure Type:** Invasive radiodiagnostic investigation.
*   **Physiological Basis:** An endoscope is introduced through the gastrointestinal tract into the duodenum to directly visualize the contour and patency of the hepatopancreatic duct system and the sphincter of Oddi.
*   **Clinical Significance:** Considered the most accurate diagnostic test for assessing both pancreatic structure and overall exocrine pancreatic function.

> [!warning] Diagram Alert
> Flowchart illustrating the Hepatopancreatic duct system and the Endoscopic Retrograde Cholangiopancreatography (ERCP) procedure steps

---
> **💡 Mnemonic for Key Pancreatic Tests:**
> **A S E** (Assess Secretions Easily)
> *   **A**mylase (Serum estimation for acute issues)
> *   **S**chilling Test (Vitamin B12 / Trypsin evaluation)
> *   **E**RCP (Structural and functional imaging)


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
