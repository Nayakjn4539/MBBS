---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 141
Date: 2026-09-18
Time: 19:14
video link:
---

# Acid phosphatase

### Basic Properties of Acid Phosphatase (ACP)

*   **Definition:** Acid Phosphatase is a hydrolytic enzyme that catalyzes the cleavage of phosphoric acid esters at an acidic pH optimum of 4 to 6.
*   **Tissue Distribution:** Synthesized and secreted by prostate cells, [[Red Cells|erythrocytes]] (RBCs), [[platelets]], [[Functions of Blood\|leukocytes]] (WBCs), [[osteoclasts]] (bone cells), [[spleen]], [[kidney]], liver, and [[pancreas]]. 
*   **Normal Reference Values:** 
    *   **Total ACP:** 0.6 to 3.1 K.A. units/100 ml (or 2.5–12 U/L).
    *   **Prostatic fraction (Tartrate-labile ACP):** 0 to 0.8 K.A. units/100 ml (or < 1 U/L).

### Fractions of Acid Phosphatase

ACP exists as multiple [[Enzyme|isoenzymes]] which are clinically differentiated based on their response to L-tartaric acid and formaldehyde:
1.  **Tartrate-labile ACP:** Specifically originates from the prostate epithelium. It is strongly inhibited by L-tartaric acid. 
2.  **Tartrate-resistant ACP (TRAP):** Originates from other tissues including osteoclasts (making it a marker for [[bone resorption]]) and erythrocytes. 
3.  **Erythrocyte ACP:** Can be selectively inactivated by 20% neutral formaldehyde. 

> [!warning] Diagram Alert
> Flowchart showing the tissue sources of Acid Phosphatase, its specific isoenzymes, and chemical inhibitors used for differentiation in clinical enzymology

### Acid Phosphatase as an Indicator of Bone Diseases

While [[Alkaline Phosphatase]] (ALP) is the primary marker for osteoblastic activity (bone formation), Acid Phosphatase is uniquely elevated in conditions characterized by prominent osteoclastic activity (bone breakdown) or specific neoplastic infiltrations into the bone marrow.

#### 1. Metastatic Prostatic Carcinoma
*   **Mechanism:** Prostate cancer frequently metastasizes to the bone, creating osteoblastic metastasis and osteolytic metastasis.
*   **ACP Pattern:** Massive elevation of total ACP and specifically the tartrate-labile ACP fraction. 
*   **Clinical Value:** Historically served as a prime tumor marker for diagnosing and monitoring the prognosis of metastasizing prostate carcinoma. A reduction in elevated ACP indicates a positive response to endocrine therapy. *(Note: Currently largely superseded by [[Prostate Specific Antigen]] (PSA), but remains biochemically significant).*

#### 2. [[Paget's Disease of Bone|Paget's Disease]] (Osteitis Deformans)
*   **Mechanism:** Characterized by highly accelerated, disorganized bone remodeling involving both overactive osteoclasts (bone resorption) and [[osteoblasts]] (bone formation).
*   **ACP Pattern:** Slight to moderate rise in serum ACP. 

#### 3. [[Hyperparathyroidism]]
*   **Mechanism:** Excess [[Parathyroid hormone]] (PTH) directly stimulates osteoclast activity, causing severe bone demineralization and calcium release.
*   **ACP Pattern:** Slight to moderate elevation in serum ACP due to extensive bone resorption.

#### 4. Osteolytic Lesions from [[Breast Carcinoma]]
*   **Mechanism:** Metastasis of [[breast cancer]] to the skeletal system often results in focal destruction of bone tissue (osteolytic lesions).
*   **ACP Pattern:** Slight to moderate increase in ACP.

#### 5. [[Gaucher's Disease]]
*   **Mechanism:** A lysosomal storage disease caused by beta-glucosidase deficiency. Glucocerebroside accumulates in the [[macrophages]] of the reticuloendothelial system. These engorged cells (Gaucher cells) heavily infiltrate the bone marrow, leading to [[osteoporosis]], bone pain, and pathological fractures. 
*   **ACP Pattern:** Marked, highly characteristic rise in non-prostatic serum ACP.

### Summary of Enzyme Elevations in Bone Pathology

| Disease Condition | Acid Phosphatase (ACP) | Alkaline Phosphatase (ALP) | Clinical Hallmarks |
| :--- | :--- | :--- | :--- |
| **Prostate Carcinoma (Bone Metastasis)** | Marked Increase (Tartrate-labile) | Marked Increase | Often osteoblastic bone lesions, highly elevated PSA. |
| **Paget's Disease** | Slight/Moderate Increase | Marked Increase | Disorganized bone remodeling, extremely high ALP. |
| **Hyperparathyroidism** | Slight/Moderate Increase | Marked Increase | Hypercalcemia, hypophosphatemia, bone demineralization. |
| **Breast Carcinoma (Osteolytic Metastasis)** | Slight/Moderate Increase | Normal to Moderate Increase | Focal bone destruction, hypercalcemia. |
| **Gaucher's Disease** | Marked Increase (Non-prostatic) | Normal | Bone marrow infiltration, massive hepatosplenomegaly. |

### Laboratory Precautions for ACP Estimation

*   **Extremely labile enzyme:** Serum enzyme assays must be performed on fresh samples immediately to prevent loss of catalytic activity.
*   **Avoid Hemolysis:** Erythrocytes are rich in ACP. A hemolyzed blood sample will release RBC-derived ACP into the serum, causing falsely high test results.

> **Mnemonic for conditions elevating Acid Phosphatase:** 
> **"POG POG"**
> **P**rostate carcinoma (metastatic to bone)
> **O**steolytic lesions (e.g., from breast cancer)
> **G**aucher's disease
> **P**aget's disease
> **O**veractive parathyroid (Hyperparathyroidism)
> **G**reat amounts of platelets (Thrombocytosis)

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
