---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 624
---

# Hemophilia B

### Definition and Overview
*   Hemophilia B, also known as [[Hemophilia B|Christmas disease]], is an inherited bleeding disorder caused by a dysfunction or deficiency of [[Coagulation Cascade)\|Factor IX]]. 
*   Factor IX is an essential plasma protein and coagulation factor that plays a central role in the [[Hemostasis#Intrinsic Pathway|intrinsic pathway]] of blood coagulation.

### Genetics and Inheritance
*   The condition is an X-linked recessive disorder. 
*   Due to its X-linked inheritance pattern, it is typically transmitted by carrier females and almost exclusively affects males.
*   It is less common than [[Hemophilia A]] (which accounts for more than 80% of all hemophilia cases).

### Biochemical Properties of Factor IX
*   **Synonyms:** Christmas factor or Plasma thromboplastin component (PTC).
*   **Molecular Weight:** 62,000 Daltons.
*   **Biochemical Nature:** It is a vitamin K-dependent coagulation factor functioning as an [[Digestion of Proteins|endopeptidase]]. It contains negatively charged gamma-carboxyglutamate residues (Gla residues) that allow it to chelate calcium and bind to phospholipid membranes.
*   **Role in Coagulation:** 
    *   In the intrinsic pathway, inactive Factor IX is converted into its active form, [[Coagulation Cascade)|Factor IXa]], by the proteolytic action of Factor XIa. 
    *   Once activated, Factor IXa works in tandem with its cofactor to activate Factor X into Factor Xa.

> [!warning] Diagram Alert
> coagulation cascade showing the intrinsic pathway highlighting the activation of factor IX by factor XIa, and subsequent activation of factor X by factor IXa

### Pathophysiology
*   A genetic deficiency in Factor IX disrupts the amplification sequence of the intrinsic pathway within the coagulation cascade.
*   The failure to efficiently generate Factor Xa severely impairs the downstream formation of a stable fibrin clot, resulting in a permanent tendency for hemorrhages.

### Clinical Features
The clinical presentation and symptoms of Hemophilia B are almost identical to those seen in Hemophilia A.
*   **Spontaneous or Traumatic Hemorrhages:** Patients exhibit a lifelong tendency for uncontrolled bleeding, even from minor traumas.
*   **Internal Bleeding:** Hemorrhages frequently occur internally, particularly within the gastrointestinal tract and into the joints (hemarthrosis).
*   **Prolonged clotting time:** Because of the missing factor, blood takes significantly longer to clot compared to a healthy individual.

### Treatment and Management
*   **Replacement Therapy:** Acute bleeding episodes and prophylaxis are managed through the administration of Factor IX concentrates, which can be synthesized safely as a recombinant DNA product.
*   **[[Gene therapy and application of genetics in medicine|Gene Therapy]]:** Hemophilia B is a prime candidate for somatic cell gene therapy. This involves inserting an expressible gene coding for Factor IX into somatic cells to restore long-term endogenous enzyme production.

### Mnemonics for Recall
*To easily remember the core facts about Hemophilia B, use this mnemonic:*
**"Ben is 9 years old on Christmas"**
*   **B**en = Hemophilia B
*   **9** = Factor IX deficiency
*   **Christmas** = Christmas disease

### Comparison: Hemophilia A vs. Hemophilia B
| Feature | Hemophilia A | Hemophilia B |
| :--- | :--- | :--- |
| **Common Name** | Classic hemophilia | Christmas disease |
| **Deficient Plasma Protein** | Factor VIII (antihemophilic factor) | Factor IX (Christmas factor) |
| **Coagulation Pathway** | Intrinsic pathway | Intrinsic pathway |
| **Inheritance Pattern** | X-linked recessive disorder | X-linked recessive disorder |
| **Vitamin K Dependent** | No | Yes (contains Gla residues) |
| **Clinical Presentation** | Prolonged bleeding time, joint and GI bleeds | Identical to Hemophilia A |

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
