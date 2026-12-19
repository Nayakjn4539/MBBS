---
status: pending
tags: []
subject: Orthopaedics
topic: Spine
up: 64
---

# Thoracolumbar Injuries

# Denis Three Column Concept

The **Denis Three Column Concept** is a widely accepted anatomical model used to assess the stability of spinal fractures, particularly in the thoracolumbar region. It was introduced by Francis Denis to improve upon the earlier two-column theory by Holdsworth. This concept is crucial for determining whether an injury is stable or unstable and subsequently guiding management.

> [!warning] Diagram Alert
> Cross-section of a vertebra divided into three zones: Anterior, Middle, and Posterior columns

### 1. Anatomy of the Three Columns

The spine is conceptually divided into three vertical columns. The integrity of these columns determines the mechanical stability of the vertebral column.

| Column | Components | Function/Significance |
| :--- | :--- | :--- |
| **Anterior Column** | • **Anterior Longitudinal Ligament (ALL)**<br>• Anterior 1/2 (or 2/3) of the **Vertebral Body**<br>• Anterior portion of the **Annulus Fibrosus** | Resists compressive forces (axial loading). Failure here typically results in simple kyphosis. |
| **Middle Column** | • **Posterior Longitudinal Ligament (PLL)**<br>• Posterior 1/2 (or 1/3) of the **Vertebral Body**<br>• Posterior portion of the **Annulus Fibrosus** | **Key to spinal stability.** Failure here distinguishes stable compression fractures from unstable burst fractures. Associated with **Retropulsion** of bone fragments into the spinal canal. |
| **Posterior Column** | • **Posterior Bony Complex** (Pedicles, Laminae, Facets, Spinous Processes)<br>• **Posterior Ligamentous Complex** (Supraspinous ligament, Interspinous ligament, Ligamentum Flavum, Facet joint capsules) | Resists tensile (distraction) forces. Failure here allows significant instability (subluxation/dislocation). |

### 2. Concept of Spinal Stability

The primary purpose of this classification is to predict the risk of further deformity or neurological deficit.

*   **Stable Injury:** Usually involves failure of only **one column** (typically the Anterior Column). The risk of progressive deformity or neurological damage is low.
*   **Unstable Injury:** Involves failure of **two or more columns**.
    *   **Mechanical Instability:** Risk of progressive kyphosis or structural collapse.
    *   **Neurological Instability:** Risk of damage to the spinal cord or cauda equina due to bone fragments (from the middle column) or translation of vertebrae.

### 3. Classification of Thoracolumbar Injuries (Based on Denis)

Denis classified major spinal injuries into four categories based on the mechanism of injury and column involvement:

#### A. Wedge Compression Fracture
*   **Mechanism:** Flexion force.
*   **Column Involvement:**
    *   **Anterior Column**: Failed (Compressed).
    *   **Middle Column**: Intact.
    *   **Posterior Column**: Intact (usually, though distraction of posterior ligaments can occur in severe flexion).
*   **Radiology:** Loss of anterior vertebral height. Posterior vertebral wall height remains maintained.
*   **Stability:** generally **Stable** (if <50% height loss).

#### B. Burst Fracture
*   **Mechanism:** Axial compression (Axial loading).
*   **Column Involvement:**
    *   **Anterior Column**: Failed (Compressed).
    *   **Middle Column**: **Failed** (Compressed).
    *   **Posterior Column**: Usually intact (but laminae may fracture).
*   **Radiology:** Loss of both anterior and posterior vertebral height. **Retropulsion** of bone fragments into the spinal canal is the hallmark. Increased interpedicular distance on AP view.
*   **Stability:** **Unstable**. High risk of neurological deficit.

#### C. Seat-belt Injury (Chance Fracture)
*   **Mechanism:** Flexion-Distraction (fulcrum is anterior to the spine, e.g., lap belt in a car crash).
*   **Column Involvement:**
    *   **Posterior Column**: Failed (Distraction/Tension).
    *   **Middle Column**: Failed (Distraction).
    *   **Anterior Column**: May be intact (acting as a hinge) or fail in compression.
*   **Pathology:** Can be purely bony (Chance fracture) or ligamentous. The vertebra is essentially pulled apart horizontally.
*   **Stability:** **Unstable**.

#### D. Fracture-Dislocation
*   **Mechanism:** Compression/Tension/Rotation/Shear.
*   **Column Involvement:** **All Three Columns** fail.
*   **Pathology:** Complete disruption of bony and ligamentous alignment.
*   **Stability:** **Grossly Unstable**. Very high incidence of complete neurological deficit (Paraplegia).

### 4. Clinical Implications

*   **Neurological Assessment:** Middle column failure (Burst fractures) necessitates careful evaluation for retropulsion causing spinal canal stenosis.
*   **Imaging:**
    *   **X-ray:** Initial screen. Look for "winking owl sign" (pedicle erosion) or increased interpedicular distance (burst fracture).
    *   **CT Scan:** Essential to assess the **Middle Column** integrity and degree of canal compromise.
    *   **MRI:** Best for assessing the **Posterior Ligamentous Complex** and spinal cord status.
*   **Treatment Decision:**
    *   **1 Column (Wedge):** Conservative (Brace/Analgesics).
    *   **2 Columns (Burst/Seat-belt):** Often Operative (Stabilization) if unstable or neurological deficit present.
    *   **3 Columns (Fracture-Dislocation):** Operative (Realignment and fixation).

---
### Mnemonic for Stability
**"One is Fun, Two is Blue, Three is Free"**
*   **One column:** Stable (Fun/Fine).
*   **Two columns:** Unstable (Blue/Sad/Needs care).
*   **Three columns:** Grossly unstable (Vertebrae are 'Free' moving/Dislocated).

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
