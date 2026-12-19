---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 513
---

# Congenital Anomalies of Lung

*Note: The detailed pathological classifications below are drawn from external medical pathology knowledge and should be independently verified for comprehensive study.*

### Congenital Anomalies of the Lung

#### 1. Pulmonary Agenesis, Pulmonary Aplasia, and Pulmonary Hypoplasia
*   **Pulmonary Agenesis**: Complete absence of the lung parenchyma, bronchi, and pulmonary vasculature. It is an extremely rare, typically unilateral defect caused by early failure of the respiratory bud to develop.
*   **Pulmonary Aplasia**: Absence of lung parenchyma and pulmonary vasculature, but a rudimentary, blind-ending bronchus is present.
*   **Pulmonary Hypoplasia**: Defective or incomplete development of the lung, resulting in markedly decreased weight and volume.
    *   **Pathogenesis**: Most commonly occurs secondary to space-occupying lesions in the fetal thoracic cavity (e.g., congenital diaphragmatic hernia) or due to decreased amniotic fluid ([[oligohydramnios]]) which restricts normal chest expansion in utero (seen in [[Agenesis of Kidneys#Potter Sequence|Potter sequence]]).
    *   **Morphology**: Small, heavy [[Anantomical development of lungs|lungs]] with fewer and smaller pulmonary acini.

#### 2. [[Bronchogenic Cyst]]
*   **Definition**: The most common foregut cyst, arising from abnormal budding of the primitive foregut.
*   **Location**: Found anywhere along the tracheobronchial tree, frequently within the mediastinum or directly within the lung parenchyma.
*   **Morphology**:
    *   *Gross*: Well-circumscribed, solitary, unilocular cyst containing clear mucoid fluid.
    *   *Microscopy*: Lined by ciliated pseudostratified columnar epithelium (normal respiratory epithelium). The fibrous cyst wall characteristically contains islands of hyaline cartilage, smooth muscle bundles, and mucous glands.
*   **Clinical Significance**: Usually incidental but can cause compression of adjacent structures or become secondarily infected, transforming into a [[lung abscess]].

#### 3. [[Pulmonary Sequestration]]
*   **Definition**: A discrete mass of lung tissue that lacks any normal connection to the airway system and receives its abnormal blood supply directly from the systemic circulation (typically branches from the aorta) rather than the [[pulmonary circulation]].
*   **Classification**:

| Feature | Intralobar Sequestration | Extralobar Sequestration |
| :--- | :--- | :--- |
| **Pleural Covering** | Shares the visceral pleura of the normal lung | Has its own separate visceral pleura |
| **Location** | Inside the normal lung lobe (usually posterior basal segments) | Outside the normal lung (usually left side) |
| **Age of Presentation** | Adulthood | Infancy / Early childhood |
| **Clinical Presentation** | Recurrent pulmonary infections / [[pneumonia]] | Respiratory distress, [[Cyanosis in newborn\|cyanosis]] |
| **Associated Anomalies** | Rare | Common (e.g., congenital diaphragmatic hernia) |
| **Venous Drainage** | Pulmonary veins | Systemic veins (e.g., azygos vein) |

> **Mnemonic for Sequestrations:**
> **IN**tralobar is **IN**side the normal pleura and presents **IN** adults (due to **IN**fections). 
> **EXTRA**lobar has an **EXTRA** pleura and presents **EARLY** in life.

#### 4. Congenital Pulmonary Airway Malformation (CPAM)
*   *Historically known as Congenital Cystic Adenomatoid Malformation (CCAM).*
*   **Definition**: A multi-cystic hamartomatous lesion of the lung characterized by abnormal bronchiolar structures and a lack of normal [[alveoli]].
*   **Morphology**:
    *   Composed of cystic and solid areas lined by cuboidal epithelium or columnar epithelium.
    *   Unlike bronchogenic cysts, the cyst walls in CPAM lack normal cartilage and bronchial mucous glands.
*   **Clinical Significance**: Frequently detected on prenatal [[ultrasonography]]. It can act as a mass lesion causing mediastinal shift and severe respiratory distress in neonates. There is a rare risk of malignant transformation into pleuropulmonary blastoma.

#### 5. Congenital Lobar Overinflation (Infantile Lobar Emphysema)
*   **Definition**: Marked overdistention of one or more pulmonary lobes (most commonly the left upper lobe).
*   **Pathogenesis**: Often results from a structural defect (e.g., cartilage deficiency) in the bronchial wall leading to a ball-valve obstruction. Air enters the lobe during inspiration but collapses the airway during expiration, trapping the air.
*   **Clinical Features**: Presents as severe, life-threatening respiratory distress in the neonatal period. Chest imaging reveals a massively hyperinflated lobe compressing adjacent structures and shifting the mediastinum.

> [!warning] Diagram Alert
> Flowchart or anatomical drawing illustrating the embryological origin and distinct anatomical locations of bronchogenic cysts, CPAM, and the two types of pulmonary sequestration

#### Major Complications of Congenital Lung Anomalies
1.  **Recurrent Infections**: Stasis of secretions in cysts and sequestrations predisposes the patient to recurrent bacterial pneumonias and lung abscesses.
2.  **Cardiopulmonary Compromise**: Large cystic lesions can compress normal lung parenchyma, causing [[hypoxia]] and [[pulmonary hypertension]].
3.  **Spontaneous Pneumothorax**: Subpleural cysts or emphysematous blebs can rupture into the pleural cavity.
4.  **Malignant Transformation**: Though rare, certain lesions carry a low baseline risk for secondary malignancies in adulthood.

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
