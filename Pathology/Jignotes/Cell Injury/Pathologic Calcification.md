---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 32
---

# Pathologic Calcification

**Pathologic calcification** is the abnormal tissue deposition of **calcium salts**, typically accompanied by smaller amounts of **[[iron]]**, **[[magnesium]]**, and other **mineral salts**. It is a common cellular response to injury and is broadly classified into two distinct types based on the underlying mechanism and the state of calcium metabolism: **Dystrophic calcification** and **Metastatic calcification**.

> [!warning] Diagram Alert
> flowchart showing the classification of pathologic calcification into dystrophic and metastatic with their key differences in tissue viability and serum calcium levels

### 1. Dystrophic Calcification

**Dystrophic calcification** is the deposition of **calcium salts** in dead, dying, or degenerating tissues. It occurs in the setting of normal **calcium metabolism** and normal **serum calcium levels** (normocalcemia). 

#### Pathogenesis
The mechanism of dystrophic calcification involves two major phases:
*   **Initiation:** 
    *   *Extracellularly:* Occurs in **membrane-bound vesicles** derived from degenerating cells. Calcium is concentrated in these vesicles due to its affinity for acidic phospholipids.
    *   *Intracellularly:* Begins within the **[[mitochondria]]** of dead or dying cells.
*   **Propagation:** Involves the progressive accumulation of calcium and phosphate, leading to the formation of **calcium hydroxyapatite** crystals. 

#### Common Sites and Examples
Calcification can happen in necrotic or degenerating tissues. 

*   **In Dead Tissues:**
    *   **Caseous necrosis**: Most commonly seen in **[[tuberculosis]]** (calcified **tuberculous lymph nodes** or lung lesions).
    *   **Liquefactive necrosis**: Within the center of chronic **[[abscesses]]**.
    *   **Fat necrosis**: Following **[[acute pancreatitis]]** (where free fatty acids combine with calcium to form calcium soaps, a process called **fat saponification**) or traumatic fat necrosis in the **breast**.
    *   **Infarcts**: Often undergo calcification over time.
    *   **Thrombi**: Calcified venous thrombi are known as **phleboliths**.
    *   **Dead Parasites**: Calcified **hydatid cysts**, **Schistosoma eggs**, and **[[cysticercosis]]**.
*   **In Degenerating Tissues:**
    *   **Atheromatous plaques**: Calcification in the necrotic core of advanced **[[atherosclerosis]]**.
    *   **Aging or damaged heart valves**: e.g., vegetations in **[[rheumatic heart disease]]** or **calcific aortic stenosis**.
    *   **Monckeberg's medial calcific sclerosis**: Calcification of the tunica media of muscular arteries in the elderly.

#### Special Morphologic Forms
*   **Psammoma bodies**: These are focal, concentric, lamellated calcifications formed when calcium deposits progressively over single necrotic cells, creating structures that resemble grains of sand. 
    > **ðŸ’¡ Mnemonic for Psammoma Bodies:**
    > **P-S-M-M**
    > *   **P** - **[[Papillary carcinoma of thyroid]]** / **Papillary renal cell carcinoma**
    > *   **S** - **Serous cystadenocarcinoma of ovary**
    > *   **M** - **[[Meningioma]]**
    > *   **M** - **Mesothelioma** (and **Prolactinoma**)
*   **Asbestos bodies** (Ferruginous bodies): Calcium and iron salts gather around slender asbestos spicules in the **[[Anantomical development of lungs|lungs]]**, creating a beaded, dumbbell appearance.

---

### 2. Metastatic Calcification

**Metastatic calcification** is the deposition of **calcium salts** in normal, living tissues. It is always associated with deranged calcium metabolism, specifically **[[hypercalcemia]]**.

#### Pathogenesis and Causes
Precipitation of calcium occurs because of abnormally high blood calcium levels. 

> **ðŸ’¡ Mnemonic for Causes of Hypercalcemia/Metastatic Calcification:**
> **R-A-T-S**
> *   **R** - **[[Acute renal failure|Renal failure]]** (Causes **[[secondary hyperparathyroidism]]** and phosphate retention).
> *   **A** - Increased absorption of Vitamin D (**Vitamin D intoxication**, **Milk-alkali syndrome**).
> *   **T** - **Tumors** and Bone Destruction (**[[Multiple myeloma]]**, **[[leukemia]]**, **metastatic bone tumors**, **Paget disease**).
> *   **S** - **[[Sarcoidosis]]** (Macrophages in granulomas activate Vitamin D) / **Systemic Primary hyperparathyroidism** (e.g., **parathyroid adenoma**).

#### Common Sites
Metastatic calcification primarily affects tissues that secrete acid (excrete hydrogen ions), leaving an internal alkaline compartment that favors calcium precipitation. The primary sites include:
1.  **Lungs**: Alveolar walls.
2.  **Kidneys**: Tubular epithelium and interstitium (leads to **[[nephrocalcinosis]]**, which can cause renal dysfunction).
3.  **Gastric mucosa**: Due to acid secretion into the stomach lumen.
4.  **[[Blood vessels]]**: Systemic arteries and veins.

> [!warning] Diagram Alert
> illustration of the human body highlighting the lungs, kidneys, stomach, and blood vessels as target sites for metastatic calcification

---

### 3. Morphology and Staining of Calcification

Whether dystrophic or metastatic, calcifications share similar macroscopic and microscopic appearances.

*   **Gross Appearance:** Calcium deposits appear as chalky white, fine granules or gritty clumps. 
*   **Microscopy (H&E Stain):** Calcium appears as deeply basophilic (blue/purple), amorphous, granular, and sometimes clumped deposits. They can be located intracellularly, extracellularly, or both. Over time, **heterotopic bone** may form at the site of calcification.
*   **Special Histochemical Stains:**
    1.  **Von Kossa stain**: Calcium appears **black** or dark brown.
    2.  **Alizarin red S**: Calcium stains **red-orange**.

---

### 4. Dystrophic vs. Metastatic Calcification 

| Feature | **Dystrophic Calcification** | **Metastatic Calcification** |
| :--- | :--- | :--- |
| **Tissue Viability** | Dead, dying, or degenerated tissues | Normal, living tissues |
| **Serum Calcium Levels** | Normal (**Normocalcemia**) | Increased (**Hypercalcemia**) |
| **Calcium Metabolism** | Normal | Deranged / Abnormal |
| **Pathogenesis** | Local changes in tissue promoting precipitation | Systemic hypercalcemia forcing precipitation |
| **Common Sites** | **Caseous necrosis**, **atheromas**, **heart valves**, aging scars | **Kidneys**, **lungs**, **gastric mucosa**, **blood vessels** |
| **Reversibility** | Usually irreversible (leaves a permanent scar/deposit) | Often reversible if the underlying hypercalcemia is corrected |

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
