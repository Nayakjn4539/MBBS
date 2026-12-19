---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Wbc, Lymph Node, Spleen And Thymus
up: 475
---

# Congestive Splenomegaly

Congestive splenomegaly is a condition characterized by the enlargement and congestion of the [[spleen]] due to chronic obstruction to the outflow of venous blood. This chronic obstruction leads to elevated hydrostatic pressure within the splenic vein. 

### Etiology
The causes of venous outflow obstruction can be broadly classified based on the anatomic location of the blockage:
*   **Intrahepatic Causes:** [[Chronic Liver Disease|Cirrhosis]] of the liver (such as alcoholic cirrhosis or pigment cirrhosis) is the most frequent cause. Severe congestive splenomegaly can also arise from [[Schistosomiasis]] due to the development of pipe-stem fibrosis.
*   **Extrahepatic Venous Causes:** Obstruction can occur due to portal vein thrombosis, splenic vein thrombosis, splenic vein stenosis, or [[Budd-Chiari syndrome]].
*   **Systemic/Cardiac Causes:** Systemic venous congestion from [[Heart failure|congestive heart failure]], particularly [[right-sided heart failure]], can back up into the portal system and affect the spleen.

### Pathogenesis and Hypersplenism
Chronic venous outflow obstruction elevates portal venous pressure, which in turn stimulates the deposition of [[Alveolar-Capillary Membrane|collagen]] in the basement membrane of the splenic sinusoids. This rigid fibrosis causes the sinusoids to appear persistently dilated. 

The resulting sluggish blood flow from the splenic cords to the sinusoids significantly prolongs the exposure of blood cells to splenic [[macrophages]]. This structural and hemodynamic alteration leads to excessive sequestration and destruction of red blood cells, granulocytes, and [[platelets]]—a hyperfunctional state termed [[Spleenomegaly and Hypersplenism#Hypersplenism|hypersplenism]]. As a result of hypersplenism, patients frequently develop pancytopenia or distinct hematologic abnormalities like [[Drug Induced Thrombocytopenia|thrombocytopenia]] and [[leukopenia]].

*Mnemonic to remember the causes of Congestive Splenomegaly:*
**CRISP**
*   **C**irrhosis of the liver
*   **R**ight-sided heart failure
*   **I**ntrahepatic block (e.g., Schistosomiasis)
*   **S**plenic vein thrombosis
*   **P**ortal vein thrombosis / [[Portal hypertension]]

### Morphologic Features

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of congestive splenomegaly leading to hypersplenism and the microscopic formation of Gamna-Gandy bodies in the red pulp

The pathological diagnosis relies heavily on distinct gross and microscopic changes reflecting chronic congestion and recurrent hemorrhage.

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | The spleen is enlarged, firm, tense, and cyanotic. In long-standing cases of chronic splenic congestion, the organ is markedly enlarged, weighing between 1000 and 5000 grams. The splenic capsule becomes remarkably thickened and fibrous. Upon sectioning, the cut surface freely oozes dark blood. |
| **Microscopic (Early Stage)** | The primary early finding is profound dilatation and congestion of the red pulp and sinusoids. |
| **Microscopic (Late Stage)** | Over time, the red pulp becomes increasingly cellular and fibrotic. This chronic fibrotic stage is historically referred to as fibrocongestive splenomegaly or Banti's spleen. There is capillarization of the sinusoids (transformation of sinusoids into capillary-like channels). The white pulp typically undergoes [[atrophy]], and the surrounding fibrous trabeculae become markedly thickened. |

### Gamna-Gandy Bodies
A distinct histological hallmark of long-standing congestive splenomegaly is the presence of siderotic nodules, classically known as [[Congestive Splenomegaly#Gamna-Gandy Bodies|Gamna-Gandy bodies]]. 
*   **Origin:** They form due to the organization of old focal hemorrhages within the congested splenic parenchyma.
*   **Composition:** These nodules are fibrotic and calcified foci that contain iron pigment.
*   **Special Stains:** The hemosiderin (iron) component stains positively with Perl's stain, while the [[calcium]] component stains positively with Von Kossa stain.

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
