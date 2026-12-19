---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 571
---

# Rotor Syndrome

### Pathophysiology of Rotor Syndrome

Rotor syndrome is a rare, benign, [[autosomal recessive]] disorder of [[bilirubin metabolism]]. It is classically characterized by chronic conjugated hyperbilirubinemia. 

*   **Biochemical Defect:** Recent studies demonstrate that the condition is caused by a deficiency of the plasma transporters OATP1B1 and OATP1B3.
*   **Genetic Basis:** This transporter deficiency arises from mutations in the SLCO1B1 and SLCO1B3 genes.
*   **Mechanism:** In normal physiology, some [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] is pumped into the portal circulation and then reuptaken by hepatocytes. In Rotor syndrome, there is a reduced reuptake of this conjugated bilirubin from the blood. 
*   **Ultimate Consequence:** This disruption leads to defective excretion of conjugated bilirubin into the [[bile]], causing it to accumulate in the bloodstream.

> [!warning] Diagram Alert
> flowchart showing the normal uptake and excretion of bilirubin in a hepatocyte versus the disruption of oatp1b1 and oatp1b3 transporters in rotor syndrome

### Clinical and Laboratory Findings

Patients with Rotor syndrome are generally asymptomatic other than exhibiting signs of mild, chronic [[jaundice]].

*   **Liver Histology:** A key defining feature of Rotor syndrome is completely normal liver histology. There is *no* dark or black staining of the liver, which is a major differentiating factor from other forms of conjugated hyperbilirubinemia.
*   **Bile Acids & Enzymes:** Serum [[bile acids]] remain within normal limits. Levels of [[gamma-glutamyl transferase]] (γ-GT) and other liver enzymes are also entirely normal.
*   **Cholestasis:** Patients do not exhibit clinical or laboratory signs of cholestasis.

### Comparison: Rotor Syndrome vs. Dubin-Johnson Syndrome

Both Rotor syndrome and [[Dubin-Johnson syndrome]] present as an autosomal recessive conjugated hyperbilirubinemia caused by defective bilirubin excretion. However, their underlying molecular defects and histological presentations differ significantly.

| Feature | Rotor Syndrome | Dubin-Johnson Syndrome |
| :--- | :--- | :--- |
| **Inheritance Pattern** | Autosomal recessive | Autosomal recessive |
| **Defective Genes** | SLCO1B1 & SLCO1B3 | ABCCA / MRP2 |
| **Defective Proteins** | OATP1B1 & OATP1B3 | MRP2 |
| **Type of Hyperbilirubinemia** | Conjugated bilirubin | Conjugated bilirubin |
| **Liver Histology** | Normal color and appearance | Grossly black appearance |
| **Cholestasis** | Absent | Absent |

### Mnemonic for Rotor Syndrome

To easily remember the key facts about Rotor syndrome, remember the word **ROTOR**:
*   **R** - **R**ecessive inheritance (Autosomal).
*   **O** - **O**ATP1B1 and OATP1B3 transporter deficiency.
*   **T** - **T**int of the liver is normal (Unlike the black liver in Dubin-Johnson syndrome).
*   **O** - **O**utflow / reuptake of conjugated bilirubin is defective.
*   **R** - **R**eally benign condition.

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
