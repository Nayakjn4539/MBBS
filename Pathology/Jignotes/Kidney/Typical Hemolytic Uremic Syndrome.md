---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 713
---

# Typical Hemolytic Uremic Syndrome

### Typical Hemolytic Uremic Syndrome (HUS)

Typical Hemolytic Uremic Syndrome (HUS) is a severe, life-threatening condition characterized by the destructive triad of microangiopathic hemolytic anemia, [[acute renal failure]], and [[Drug Induced Thrombocytopenia|thrombocytopenia]]. It is primarily a disease of the pediatric population.

#### Etiology and Pathogenesis
*   **Causative Agent:** Typical Hemolytic Uremic Syndrome usually occurs in children and is most frequently caused by an intestinal infection with Escherichia coli serotype O157:H7. 
*   **Vascular Injury:** The bacterial infection produces toxins that cause significant endothelial injury specifically located at the arteriole-capillary junctions. 
*   **Thrombus Formation:** This focal endothelial injury leads to the abnormal activation of [[platelets]], which rapidly consume circulating platelets and result in the formation of microthrombi within the small vessels of the kidney.
*   **Red Cell Destruction:** As red blood cells are forced through these partially occluded, fibrin- and thrombus-laden microvessels, they are mechanically sheared and destroyed, leading to microangiopathic hemolytic anemia.

> [!warning] Diagram Alert
> flowchart showing intestinal e. coli infection leading to endothelial injury platelet activation microthrombi formation and subsequent mechanical red cell shearing and renal failure

#### Clinical Features
The classic presentation of Typical Hemolytic Uremic Syndrome revolves around a distinct triad of symptoms, though it shares a broader pathophysiological spectrum (pentad) with [[Thrombotic Thrombocytopenic Purpura]] (TTP). 

*   **The Classic Triad**:
    1.  **Thrombocytopenia:** Manifests as bleeding tendencies, petechiae, or purpura due to the systemic consumption of platelets in the microthrombi.
    2.  **Acute renal failure:** The most prominent clinical feature of HUS, caused by the occlusion of renal microvasculature.
    3.  **Microangiopathic hemolytic anemia (MAHA):** Causes severe pallor, fatigue, and jaundice due to intravascular hemolysis.

*   **Mnemonic for HUS Triad:** 
    **ART** 
    **A** - [[Definition and Classification of Anemia|Anemia]] (Microangiopathic hemolytic)
    **R** - Renal failure (Acute)
    **T** - Thrombocytopenia

#### Comparison of HUS and TTP Clinical Pentad
While HUS and TTP share a similar clinical pentad, the dominant features dictate the diagnosis. 

| Clinical Feature | Typical HUS | TTP |
| :--- | :--- | :--- |
| **[[Fever]]** | Present | Present |
| **Microangiopathic hemolytic anemia** | Present | Present |
| **Thrombocytopenia** | Present | Present |
| **Renal abnormality** | **Most common and dominant feature** | Present, but less severe |
| **Neurological abnormality** | Present, but less severe | **Most common and dominant feature** |

#### Laboratory and Peripheral Smear Findings
The diagnosis heavily relies on the evaluation of the [[Myelophthisic Anemia#Peripheral Blood Smear|peripheral blood smear]] and renal function tests.

*   **Peripheral blood smear:** The hallmark of Typical Hemolytic Uremic Syndrome is the presence of mechanically damaged, fragmented red cells. These irregularly shaped cells are morphologically identified as schistocytes, helmet cells, and burr cells. 
*   **Platelet Count:** Markedly reduced due to consumption in microthrombi.
*   **Renal Function Tests:** Elevated blood urea nitrogen (BUN) and serum creatinine, reflecting acute renal failure.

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
