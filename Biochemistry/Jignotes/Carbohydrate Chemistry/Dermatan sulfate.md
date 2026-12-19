---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 179
---
# Dermatan sulfate

### Overview
Dermatan sulfate is a widely distributed glycosaminoglycan (GAG) or mucopolysaccharide belonging to the class of heteropolysaccharides. It plays a crucial structural role in the [[Pathogenesis of Atherosclerosis|extracellular matrix]] (ECM) and covalently attaches to core proteins to form [[Mucopolysaccharides#Proteoglycans|proteoglycans]]. 

### Structure and Composition
*   **Repeating Disaccharide Unit:** It is composed of alternating units of an acidic sugar and an amino sugar.
    *   **Acidic Sugar:** Predominantly L-iduronic acid.
    *   **Amino Sugar:** N-acetylgalactosamine.
*   **Linkage:** The L-iduronic acid is attached via an $\alpha$-1,3 glycosidic linkage to N-acetylgalactosamine.
*   **Sulfation:** The sulfate moiety is typically esterified at the C-4 position of the N-acetylgalactosamine molecule.
*   **Epimerization:** L-iduronic acid is the C-5 epimer of D-glucuronic acid. During synthesis, D-glucuronic acid is incorporated into the polymer and is subsequently epimerized to L-iduronic acid by a 5'-epimerase; because this conversion is often incomplete, dermatan sulfate chains contain variable amounts of D-glucuronic acid alongside L-iduronic acid.

> [!warning] Diagram Alert
> Chemical structure of the repeating disaccharide unit of dermatan sulfate showing L-iduronic acid and N-acetylgalactosamine-4-sulfate

### Tissue Distribution
Dermatan sulfate is widely distributed in mammalian tissues. Its major locations include:
*   **Skin (Dermis):** It is the principal glycosaminoglycan found in the skin.
*   **[[Blood vessels]]:** Prominently found in the tunica intima of arterial walls.
*   **Heart valves**.
*   **[[Sclera]]** of the eye.

### Biological Functions
*   **Structural Integrity:** It contributes to the pliability of the skin and maintains the overall shape of tissues. In the eye, it is critical for maintaining the specific shape of the sclera.
*   **Coagulation & Wound Repair:** It possesses weak anticoagulant properties, and for this reason, it has occasionally been referred to as $\beta$-heparin. However, it has only minimal whole-blood anticoagulant and blood lipid-clearing activities compared to true [[heparin]]. It also plays a role in wound repair and resistance to infection.
*   **Role in Atherosclerosis:** Dermatan sulfate is synthesized by arterial smooth muscle cells. It can bind directly to plasma [[low-density lipoproteins]] (LDL). Because smooth muscle cells proliferate in atherosclerotic lesions, the interaction between dermatan sulfate and [[Low Density Lipoprotein|LDL]] makes it an atherogenic GAG, playing an important role in the development of the atherosclerotic plaque.

### Clinical Significance: Mucopolysaccharidoses (MPS)
The degradation of dermatan sulfate occurs step-wise in [[lysosomes]] via specific acidic hydrolases. Inherited genetic deficiencies in these enzymes lead to a group of [[lysosomal storage diseases]] known as [[mucopolysaccharidoses]] (MPS), which are characterized by the abnormal intralysosomal accumulation and urinary excretion of dermatan sulfate (often alongside heparan sulfate).

| Disease | MPS Type | Deficient Enzyme | Clinical Features (related to GAG accumulation) |
| :--- | :--- | :--- | :--- |
| **[[Lysosomal storage disorders\|Hurler syndrome]]** | MPS I H | $\alpha$-L-iduronidase | Coarse facial features, corneal clouding, severe developmental disability, hepatosplenomegaly. |
| **Scheie syndrome** | MPS I S | $\alpha$-L-iduronidase (partial defect) | Milder form; normal intelligence, corneal clouding, joint stiffness, physical deformity. |
| **Hunter syndrome** | MPS II | Iduronate sulfatase | X-linked recessive; no corneal clouding, skeletal abnormalities, intellectual disability. |
| **Maroteaux-Lamy syndrome** | MPS VI | N-acetylgalactosamine 4-sulfatase (Arylsulfatase B) | Normal intelligence, corneal clouding, severe skeletal deformities. |
| **Sly syndrome** | MPS VII | $\beta$-Glucuronidase | Hepatosplenomegaly, skeletal deformity, short stature, corneal clouding. |

> **Mnemonic:** 
> To easily remember its primary locations, think **Derma**tan = **Dermis** (Skin), and imagine it forming a tough outer layer to protect the **Heart** (valves) and **Vessels**. 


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
