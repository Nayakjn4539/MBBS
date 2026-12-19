---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 632
---
# Autoimmune Hepatitis

**Definition**  
Autoimmune hepatitis, also known as lupoid hepatitis, is an organ-specific (localised) autoimmune disease characterized by a chronic, progressive hepatocellular injury. It is a form of chronic hepatitis driven by an aberrant immune response against the host's own [[Bilirubin Metabolism|hepatocytes]], accompanied by multiple immunologic abnormalities.

> [!warning] Diagram Alert
> Histopathological features of autoimmune hepatitis showing interface hepatitis, plasma cell predominance, and hepatocyte rosettes

---

#### Serological Markers and Diagnosis
The diagnosis of autoimmune hepatitis often follows the detection of a persistent elevation of aminotransferases in a patient with a hepatocellular pattern of injury. When viral serology and drug/toxin screens are negative, autoantibody testing is crucial. 

The disease is strongly associated with the following circulating autoantibodies:
*   **Antinuclear antibodies (ANA):** Commonly positive in patient serum.
*   **Anti-smooth muscle antibodies (ASMA):** Highly characteristic, particularly for autoimmune hepatitis type 1.
*   **Antineutrophil cytoplasmic antibodies (ANCA):** Can also be positive in cases of autoimmune hepatitis.

| Autoantibody | Association in Autoimmune Hepatitis |
| :--- | :--- |
| **ANA** | Nonspecific but frequently positive |
| **ASMA** | Diagnostic marker for autoimmune hepatitis type 1 |
| **ANCA** | May be present |

*(Note: If autoantibodies remain inconclusive in the setting of elevated aminotransferases, a [[liver biopsy]] is indicated to confirm the diagnosis.)*

---

#### Histopathology (Microscopic Features)
A liver biopsy is the definitive method to diagnose autoimmune hepatitis. The microscopic morphology is defined by a highly active, inflammatory profile. 

The **diagnostic histopathological features** include:
1.  **Severe Interface hepatitis:** Prominent inflammatory spillover from the portal tracts into the adjacent hepatic parenchyma, destroying the limiting plate.
2.  **Predominance of plasma cells:** The inflammatory infiltrate is exceptionally rich in plasma cells.
3.  **Rosetting of hepatocytes:** The liver cells arrange themselves in pseudoglandular or rosette-like clusters as a regenerative/reactive phenomenon.
4.  **Confluent necrosis:** Extensive areas of liver cell death connecting different zones of the hepatic lobules.

---

#### 🧠 **Mnemonic for Histopathology of Autoimmune Hepatitis**
To remember the four classic microscopic features, think of the acronym **C R I P**:
*   **C** - **Confluent necrosis**
*   **R** - **Rosetting** of hepatocytes
*   **I** - **Interface hepatitis** (severe)
*   **P** - **Plasma cells** predominance 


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
