---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 91
---

# Cardiogenic Shock

**Definition**
Cardiogenic shock is a life-threatening clinical state of circulatory failure and systemic tissue hypoperfusion resulting from a primary failure of the heart to pump blood adequately. This leads to significantly reduced [[cardiac output]], [[Postural Hypotension|hypotension]], and subsequent cellular hypoxia. 

**Aetiology and Classification**
The causes of cardiogenic shock can be broadly divided based on the underlying mechanical or functional derangement of the myocardial pump:

| Category | Specific Causes |
| :--- | :--- |
| **Intrinsic Myocardial Damage** | Massive [[Myocardial Infarction)\|myocardial infarction]] (most common), ventricular rupture, [[Ventricular Arrythmias#Ventricular Arrhythmias\|ventricular arrhythmias]], [[myocarditis]], cardiomyopathies |
| **Extrinsic Compression (Deficient Filling)** | Cardiac tamponade (e.g., from haemopericardium) |
| **Outflow Obstruction** | Massive [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]], ball valve thrombus (e.g., in left atrium), tension pneumothorax, dissecting aortic aneurysm |
| **Mechanical Abnormalities** | Severe valvular failure (stenosis or incompetence), [[ventricular septal defect]], [[hypertrophic cardiomyopathy]] |

*Mnemonic for causes of Cardiogenic Shock:* **CHAMP**
*   **C**ardiac tamponade 
*   **H**eart muscle damage (Myocardial infarction)
*   **A**rrhythmias 
*   **M**echanical/Valvular defects
*   **P**ulmonary embolism

### Pathogenesis and Pathophysiology
The central pathophysiological defect in cardiogenic shock is the profound reduction in cardiac output despite adequate intravascular volume. 

1. **Decreased Forward Flow**: Severe left ventricular dysfunction reduces stroke volume and cardiac output, leading to decreased tissue perfusion and cellular hypoxia.
2. **Compensatory Mechanisms (Early Phase)**: The drop in blood pressure triggers baroreceptor reflexes, leading to the release of [[catecholamines]], antidiuretic hormone ([[Antidiuretic Hormone|ADH]]), and activation of the [[renin-angiotensin-aldosterone system]]. This results in [[tachycardia]] and peripheral vasoconstriction to shunt blood to vital organs (brain and heart).
3. **Backward Failure and Pulmonary Edema**: Left-sided heart failure impedes the entry of blood from the pulmonary veins into the left atrium. This increases hydrostatic pressure in the pulmonary vasculature, forcing fluid into the pulmonary interstitial space and alveoli, resulting in [[Hemodynamic Pulmonary Edema|pulmonary edema]].
4. **Progressive Phase**: Widespread tissue hypoxia shifts cellular metabolism from aerobic respiration to [[anaerobic glycolysis]], producing excessive [[Lactic Acid Formation|lactic acid]] and causing [[metabolic acidosis]]. Acidosis blunts the vasomotor response, leading to pooling of blood in the microcirculation.
5. **Irreversible Phase**: Severe ischemia induces widespread endothelial injury, leakage of [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]], and downward spiral leading to multiorgan dysfunction syndrome (MODS) and death.

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of cardiogenic shock, starting from myocardial pump failure leading simultaneously to decreased cardiac output (systemic hypoperfusion/hypoxia) and increased pulmonary venous pressure (pulmonary edema)

### Morphological Findings in Target Organs
The cellular and tissue effects of cardiogenic shock are essentially those of hypoxic injury combined with microvascular thrombosis. 

*   **Heart**: Displays features of the underlying cause, most commonly coagulative necrosis indicative of an acute myocardial infarction. Subendocardial hemorrhages and contraction band necrosis may also be seen.
*   **Kidneys**: Severe hypoperfusion leads to [[Acute kidney Injury|acute tubular necrosis]] (ATN). Grossly, the kidneys are swollen and pale with congested medullary regions. Microscopically, there is focal necrosis of tubular epithelial cells and pigmented casts (muddy brown casts) in the tubular lumens.
*   **Lungs**: Grossly heavy and boggy due to pulmonary edema. In advanced stages (especially if complicated by sepsis/trauma), it can develop into diffuse alveolar damage (DAD), clinically known as "shock lung".
*   **Liver**: Shows centrilobular congestion and centrilobular necrosis (Zone 3 necrosis) due to relative hypoxia. Grossly, this appears as a mottled "nutmeg liver".
*   **Brain**: Changes of hypoxic encephalopathy, varying from transient confusion to widespread neuronal necrosis (especially in vulnerable areas like the hippocampus and Purkinje cells) or watershed infarcts.
*   **Adrenal Glands**: Cortical cell lipid depletion is commonly seen, representing a pronounced stress response and increased use of stored lipids for steroid synthesis.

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
