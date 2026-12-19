---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 55
---

# Systemis effects of Inflammation

# Systemic Effects of Inflammation

The systemic changes associated with acute inflammation are collectively referred to as the **acute-phase response** or the **systemic inflammatory response syndrome (SIRS)**. While inflammation is typically a localized response, severe infections or significant tissue damage can trigger a widespread systemic reaction. 

## Pathogenesis
These systemic effects are primarily driven by **[[Cytokines|cytokines]]** produced by activated [[Functions of Blood\|leukocytes]] (such as macrophages) in response to injurious stimuli like infections, immune reactions, or toxins. 
The most critical cytokines mediating the acute-phase response are:
*   **Tumor Necrosis Factor (TNF)**
*   **Interleukin-1 (IL-1)**
*   **Interleukin-6 (IL-6)**

## Clinical and Pathologic Manifestations

### 1. Fever
*   Fever is one of the most prominent clinical signs of the systemic inflammatory response, particularly in infectious processes.
*   It is mediated by **pyrogenic cytokines**—mainly **IL-1** and **IL-6**.
*   *Mechanism:* Exogenous pyrogens (e.g., bacterial products) stimulate leukocytes to release endogenous pyrogens (IL-1, TNF). These cytokines act on the thermoregulatory center in the Adrenal Gland, increasing the local synthesis of prostaglandins, which resets the body's temperature set-point to a higher level.

### 2. Leukocytosis
*   An elevation in the peripheral blood leukocyte count is a common feature of inflammatory reactions, especially those caused by bacterial infections.
*   Initially driven by the accelerated release of cells from the bone marrow post-mitotic reserve pool (mediated by cytokines like TNF and IL-1), and later by increased production of leukocytes stimulated by colony-stimulating factors.

### 3. Acute-Phase Reactants (Proteins)
These are plasma proteins, primarily synthesized in the **liver**, whose concentrations change significantly during inflammatory states. Their production is largely up-regulated by cytokines, particularly **IL-6**. They are categorized based on whether their serum levels increase or decrease during inflammation.

| Category | Examples | Clinical Significance / Function |
| :--- | :--- | :--- |
| **Positive Acute-Phase Reactants** <br>*(Levels INCREASE during inflammation)* | **[[C-Reactive Protein#C-Reactive Protein\|C-reactive protein]] (CRP)** | An important inflammatory marker and a predictor of [[Myocardial Infarction)\|myocardial infarction]] (MI). |
| | **[[Fibrinogen]]** | Binds to red blood cells, causing them to form rouleaux that sediment more rapidly, thereby increasing the **[[ESR\|erythrocyte sedimentation rate]] (ESR)**. |
| | **Serum Amyloid-A (SAA)** | A precursor protein; prolonged elevation during chronic inflammation can lead to secondary (AA) **[[amyloidosis]]**. |
| | **Hepcidin** | The master regulator of iron metabolism. Elevated levels sequester iron in macrophages, contributing to the **anemia of chronic disease**. |
| | **Ferritin** | Iron storage protein. |
| | **Haptoglobin** | Binds free circulating hemoglobin. |
| | **[[Ceruloplasmin]]** | Copper-carrying protein. |
| | **[[Coagulation Cascade)\|Factor VIII]]** & **Von Willebrand Factor (vWF)** | Pro-coagulant factors that predispose the host to thrombosis. |
| **Negative Acute-Phase Reactants** <br>*(Levels DECREASE during inflammation)* | **[[Albumin]]** | The major plasma protein. |
| | **[[Iron\|Transferrin]]** | Iron transport protein. |
| | **Transcortin** | Corticosteroid-binding globulin. |

### 4. Other Systemic Manifestations
*   **Behavioral and physiological changes:** Patients often present with increased sleep (somnolence/lethargy), loss of appetite (anorexia), and weight loss.
*   **[[Septic Shock]]:** In severe bacterial infections (sepsis), the massive systemic release of cytokines (a "cytokine storm," heavily involving TNF) can lead to a catastrophic clinical triad:
    *   Systemic vasodilation resulting in profound hypotension.
    *   Widespread endothelial injury and activation of the coagulation cascade, leading to **disseminated intravascular coagulation (DIC)**.
    *   Metabolic disturbances.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of the acute-phase response, starting from local injury/infection leading to macrophage activation, subsequent release of cytokines (TNF, IL-1, IL-6), and their specific systemic effects on the brain (fever, sleep), liver (acute-phase proteins), and bone marrow (leukocytosis)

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
