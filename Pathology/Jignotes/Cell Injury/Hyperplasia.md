---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 25
---

# Hyperplasia

### Definition and Core Concepts
Hyperplasia is a form of cellular adaptation characterized by an absolute increase in the *number* of parenchymal cells in an organ or tissue, which frequently results in the gross enlargement of that structure. 
* It often occurs simultaneously with [[Hypertrophy]] (an increase in cell *size*), and both processes may be triggered by the exact same external stimuli.
* Unlike hypertrophy, hyperplasia can **only** occur if the tissue contains a cell population capable of synthesizing [[DNA]] and undergoing [[mitosis]].

> [!warning] Diagram Alert
> illustration comparing normal cells to hypertrophied cells (increased size) and hyperplastic cells (increased number)

### Pathogenesis and Mechanism
The increase in cell number in hyperplastic tissues is driven by two main mechanisms:
1. **Growth factor-driven proliferation:** Activation of intracellular signaling pathways stimulates the proliferation of mature, pre-existing cells.
2. **Stem cell recruitment:** Increased output and differentiation of new cells from tissue-resident [[Haematopoetic Stem cell transplantation|stem cells]].

At a cellular level, appropriate stimuli trigger the recruitment of resting cells from the G0 phase of the [[cell cycle]] to re-enter the cell cycle, replicate their DNA, and undergo mitotic division.

### Cellular Susceptibility to Hyperplasia
The capacity of an organ to undergo hyperplasia depends entirely on its native cell population's regenerative ability. 

| Cell Type Category | Proliferative Capacity | Susceptibility to Hyperplasia | Examples |
| :--- | :--- | :--- | :--- |
| **Labile cells** | Continuously dividing | Extremely high | Epithelial cells of the skin, mucous membranes, bone marrow, [[lymph nodes]] |
| **Stable cells** | Quiescent (G0 phase) but can divide if stimulated | High | Parenchymal cells of the liver, [[pancreas]], kidneys, [[Adrenal Glands - Anatomy and Physiology\|adrenal glands]], [[thyroid gland]] |
| **Permanent cells** | Non-dividing | None (can only undergo hypertrophy) | Neurons, cardiac myocytes, skeletal muscle fibers |

### Classification and Examples
Hyperplasia is broadly categorized into two major types: **Physiologic** and **Pathologic**.

#### 1. Physiologic Hyperplasia
Occurs as a normal, adaptive response to the body's functional demands or due to normal hormonal fluctuations. It is further divided into two sub-categories:

* **Hormonal Hyperplasia:** 
  * *Example 1:* Proliferation of the glandular epithelium of the female breast during puberty and pregnancy (usually accompanied by glandular hypertrophy).
  * *Example 2:* Normal physiological thickening of the uterine endometrium during the proliferative phase of the [[menstrual cycle]].
* **Compensatory Hyperplasia:** 
  * *Example 1:* Liver regeneration. Following a partial hepatectomy (e.g., removing a lobe for donation), the remaining [[Bilirubin Metabolism|hepatocytes]] proliferate extensively so that the organ quickly grows back to its original mass.
  * *Example 2:* Bone marrow hyperplasia. In the setting of acute blood loss or hemolysis, increased [[erythropoietin]] levels stimulate the exponential growth of red blood cell progenitors.

#### 2. Pathologic Hyperplasia
Usually caused by excessive or inappropriate actions of hormones or growth factors acting on target cells. Although the cells are proliferating abnormally, the process is still controlled and remains *reversible* if the offending stimulus is removed.

* **Excessive Hormonal Stimulation:**
  * **[[Endometrial hyperplasia]]:** An absolute or relative increase in [[estrogen]] (without counterbalancing [[progesterone]]) causes abnormal proliferation of endometrial glands. This manifests clinically as abnormal uterine bleeding and constitutes a fertile soil for neoplastic transformation into endometrial carcinoma.
  * **[[Benign prostatic hyperplasia]] (BPH):** Aging-related changes in [[androgens]] stimulate the proliferation of prostatic glandular and stromal cells, often compressing the [[urethra]].
* **Viral Infections:**
  * **[[Human Papilloma Virus|Human papillomavirus]] (HPV):** Certain viral strains produce factors that interfere with host proteins regulating cell proliferation (e.g., inactivating tumor suppressor genes). This results in localized hyperplastic masses such as skin warts (verrucae) or mucosal lesions.
* **Chronic Irritation/Inflammation:**
  * **Pseudocarcinomatous hyperplasia:** A reactive, hyperplastic overgrowth of the [[epidermis]] seen in chronic non-healing ulcers or underlying chronic inflammation, often mimicking [[squamous cell carcinoma]].
  * **Fibrocystic breast disease:** Characterized by intraductal epithelial hyperplasia resulting from hormonal imbalances.

> [!warning] Diagram Alert
> flowchart showing the classification of hyperplasia into physiological and pathological types with corresponding examples for each branch

### Hyperplasia vs. Hypertrophy
Since these two adaptive processes often occur simultaneously, distinguishing their fundamental mechanisms is highly tested.

| Feature | Hyperplasia | Hypertrophy |
| :--- | :--- | :--- |
| **Definition** | Increased *number* of cells | Increased *size* of individual cells |
| **Primary Mechanism** | Cellular division via mitosis | Increased synthesis of intracellular structural proteins and organelles |
| **Vulnerable Cell Types** | Labile cells and Stable cells | Permanent cells (and others) |
| **Classic Pathologic Example** | Benign prostatic hyperplasia (BPH) | Left ventricular hypertrophy (LVH) in [[systemic hypertension]] |

### Clinical Significance and Prognosis
* **Reversibility:** Like all cellular adaptations, hyperplasia is completely reversible. If the excessive hormonal or growth factor stimulation ceases, the hyperplastic tissue will regress to its normal state.
* **Precursor to Cancer:** While hyperplasia itself is *not* cancer, prolonged pathologic hyperplasia represents a highly vulnerable environment. The constant cell division increases the statistical risk of genetic mutations, which can progress to dysplasia and ultimately [[Molecualr Basis of Cancer|cancer]] (e.g., Endometrial hyperplasia $\rightarrow$ Endometrial carcinoma). *Note: BPH is a notable exception and does not serve as a direct precursor to prostate cancer.*

> **Mnemonic for Types of Hyperplasia:** 
> **"C H O P"**
> **C**ompensatory (Liver regeneration, bone marrow)
> **H**ormonal (Breast in pregnancy)
> **O**nco-viruses (HPV causing warts)
> **P**athologic (Endometrial hyperplasia, BPH)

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
