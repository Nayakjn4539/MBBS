---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 515
---

# Hemodynamic Pulmonary Edema

### Hemodynamic Pulmonary Edema (Chronic Venous Congestion of the Lung)

Hemodynamic pulmonary edema is a severe pathological condition characterized by the accumulation of fluid in the extravascular spaces and [[alveoli]] of the lungs, primarily driven by an imbalance in hemodynamic forces. This process is classically observed in the clinical and pathological setting of chronic passive congestion (CVC) of the lung. 

#### Etiology
The most common underlying trigger for hemodynamic pulmonary edema is an elevation in pulmonary venous pressure due to left-sided cardiac pathologies. Major causes include:
*   **[[Left-sided heart failure]]:** Most frequently developing secondary to coronary artery disease or systemic [[Systemic hypertension|hypertension]].
*   **[[Heart Disease in Pregnancy#Mitral Stenosis|Mitral stenosis]]:** A classical sequela of [[rheumatic heart disease]] which mechanically obstructs blood flow from the left atrium to the left ventricle.

#### Pathogenesis
The mechanism underlying the development of [[Hemodynamic Pulmonary Edema|pulmonary edema]] is sequential and relies heavily on retrograde pressure alterations within the pulmonary vasculature:
1. **Pressure Back-up:** Reduced left ventricular output or obstructed flow at the mitral valve leads to increased pressure in the left atrium.
2. **Fluid Exudation:** This pressure is transmitted retrogradely into the pulmonary veins and the pulmonary capillary bed, resulting in a marked increase in hydrostatic pressure. 
3. **Edema Formation:** Due to elevated hydrostatic pressure, fluid transudates into the pulmonary interstitial space and eventually floods the alveolar spaces, causing life-threatening [[hypoxia]].
4. **Alveolar Hemorrhage:** Chronically elevated pressure causes the rupture of engorged alveolar capillaries, resulting in microhemorrhages into the alveolar spaces.
5. **Macrophage Activation:** The extravasated red blood cells undergo breakdown, liberating an iron-containing pigment known as hemosiderin.
6. **Formation of Heart Failure Cells:** Alveolar macrophages phagocytose the hemosiderin pigment, transforming into hemosiderin-laden macrophages, pathologically termed heart failure cells or siderophages.

> [!warning] Diagram Alert
> Flowchart depicting the step-by-step pathogenesis of hemodynamic pulmonary edema from left-sided heart failure to the formation of heart failure cells

#### Morphological Features

**Gross Morphology**
*   The affected [[Anantomical development of lungs|lungs]] are heavy, firm, and demonstrate a dark red or cyanotic appearance.
*   Because of the chronic deposition of iron and concurrent fibrosis, this gross appearance is classically termed **brown induration** of the lungs.

**Microscopic Features**
*   **Vascular changes:** Marked distension and congestion of capillaries within the alveolar septa.
*   **Fibrosis:** Thickened alveolar septa resulting from an increase in fibrous connective tissue, which is responsible for the firm consistency of the lung parenchyma.
*   **Cellular exudate:** The hallmark presence of numerous heart failure cells (brown, granular, hemosiderin-laden macrophages) residing within the alveolar spaces.

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Heavy, firm, dark red lungs; characteristic **brown induration** |
| **Alveolar Septa** | Thickened and fibrotic with congested capillaries |
| **Alveolar Spaces** | Filled with transudative fluid and heart failure cells |
| **Special Stains** | Prussian blue stain or Perl's stain is used to demonstrate iron in hemosiderin-laden macrophages |

#### Clinical Consequences
*   Severe [[Common Respiratory symptoms#Dyspnea|dyspnea]] and respiratory distress.
*   Life-threatening hypoxia due to fluid-filled alveoli hindering gas exchange.
*   Predisposition to secondary pulmonary infections.

***

**Mnemonic to remember the sequence of Hemodynamic Pulmonary Edema:**
**FAIL** 
*   **F**ailing left heart (Primary cause)
*   **A**lveolar septal thickening (Fibrosis)
*   **I**ncreased hydrostatic pressure (Mechanism)
*   **L**eaky capillaries leading to heart failure cells (Microscopic hallmark)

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
