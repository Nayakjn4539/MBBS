---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 197
---

# Hemodialysis-Associated Amyloidosis

### Definition
Hemodialysis-associated amyloidosis is a specific form of systemic amyloidosis that occurs as a complication in patients with [[chronic renal failure]] who are on long-term hemodialysis. It is characterized by the extracellular deposition of amyloid fibrils composed of beta2-microglobulin.

### Etiopathogenesis
*   **Precursor Protein:** The precursor to the amyloid fibril is beta2-microglobulin ($A\beta_2m$), a normal serum protein.
*   **Mechanism of Accumulation:** In patients with [[chronic kidney disease]] undergoing long-term hemodialysis, this protein is not effectively filtered through standard dialysis membranes. 
*   **Fibril Formation:** The persistently high serum levels of beta2-microglobulin lead to its misfolding, aggregation, and subsequent deposition in the extracellular spaces as insoluble amyloid fibrils.

> [!warning] Diagram Alert
> Flowchart showing chronic renal failure -> elevated serum beta-2 microglobulin -> inability to cross dialysis membrane -> tissue deposition of Abeta2m -> clinical manifestations

### Biochemical Composition
| Feature | Description |
| :--- | :--- |
| **Clinicopathological Category** | Haemodialysis-related amyloidosis |
| **Major Fibril Protein** | $A\beta_2m$ |
| **Precursor Protein** | beta2-microglobulin |
| **Associated Condition** | Chronic renal failure on long-term dialysis |

### Organ Involvement and Clinical Features
Unlike other forms of systemic amyloidosis (like AL or AA type) which predominantly affect the kidneys, liver, or spleen, $A\beta_2m$ has a strong predilection for **osteoarticular tissues**.
*   **[[Carpal Tunnel Syndrome]]:** This is the most prominent and classic clinical presentation. Massive amyloid deposition in the carpal ligament of the wrist leads to the compression of the median nerve.
*   **Joints and Tendon Sheaths:** Extensive amyloid deposition occurs in the synovium, joints, and tendon sheaths, leading to joint stiffness, pain, and restricted mobility.
*   **Bone Lesions:** Accumulation of beta2-microglobulin amyloid can also cause cystic bone lesions and pathological fractures over time.

> **Mnemonic:** **"B2M"** for Hemodialysis Amyloidosis:
> **B**ones and Joints (synovium, tendon sheaths)
> **2** (Beta-**2** Microglobulin)
> **M**edian nerve compression (Carpal Tunnel Syndrome)

### Histopathological Diagnosis
*   **Biopsy:** Demonstration of amyloid in affected tissues (e.g., synovium or gingival tissues).
*   **Staining:** 
    *   **Light Microscopy:** Appears as an amorphous, eosinophilic, hyaline, extracellular substance on routine H&E stain.
    *   **Congo Red Stain:** Imparts a pink/red color to the tissue deposits under ordinary light.
    *   **Polarizing Microscopy:** Demonstrates a characteristic **apple-green birefringence**, confirming the cross-$\beta$-pleated sheet configuration of the amyloid fibrils.
*   **Immunohistochemistry:** Positive staining specifically for beta2-microglobulin can confirm the exact biochemical nature of the amyloid deposits.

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
