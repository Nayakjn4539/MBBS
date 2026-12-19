---
status: pending
tags: []
subject: Orthopaedics
topic: Radiology And Imaging
up: 222
---
# Bone Scans

# Bone Scintigraphy (Radionuclide Scanning)

**Bone Scintigraphy**, commonly known as a **Bone Scan**, is a nuclear medicine imaging technique used to diagnose various bone conditions by detecting areas of increased or decreased metabolic activity in the skeleton. It is particularly valued for its high sensitivity in detecting lesions earlier than plain radiographs.

### Mechanism of Action
The fundamental principle of a bone scan relies on **osteoblastic activity** and **skeletal vascularity**.
*   **Radioisotope:** The most commonly used radiopharmaceutical is **99m technetium hydroxymethylene diphosphonate (99mTc-HDP)**.
*   **Administration:** This "bone-seeking" isotope is injected intravenously.
*   **Uptake:** The isotope circulates in the blood and adsorbs onto the [[hydroxyapatite crystals]] in the bone. The degree of uptake is directly proportional to:
    1.  **Blood flow:** Hyperemia delivers more isotope to the site.
    2.  **Osteoblastic activity:** Areas of rapid bone turnover or new bone formation absorb more isotope.
*   **Detection:** The gamma radiation emitted by the patient is recorded using a gamma camera or rectilinear scanner to produce an image of the skeleton.

---

### Phases of Bone Scanning
A standard bone scan can provide information at different time intervals, often referred to as a "three-phase bone scan":

1.  **Blood Phase (Flow Phase/Angiogram):**
    *   Images are taken immediately after injection.
    *   **Significance:** Increased uptake signifies **hyperemia** (increased blood flow), which is a non-specific sign of acute inflammation.
2.  **Blood Pool Phase:**
    *   Images taken a few minutes after injection showing tracer in the soft tissues.
3.  **Bone Phase (Static Phase):**
    *   Images taken about **3 to 4 hours** later.
    *   **Significance:** Activity during this phase suggests **new bone formation**. This clears the soft tissue background and highlights skeletal pathology.

> [!warning] Diagram Alert
> Illustration of a whole-body bone scan showing 'hot spots' (dark areas) in the ribs and spine indicative of metastasis

---

### Interpretation of Findings

The interpretation depends on the intensity of the signal emitted from the bone.

| Finding | Appearance | Physiological Basis | Common Causes |
| :--- | :--- | :--- | :--- |
| **Hot Spot** | Dark/Black area (Increased uptake) | Increased blood flow and osteoblastic activity. | • **Stress fractures**<br>• **[[Infections Of Bone\|Osteomyelitis]]** (Acute/Chronic)<br>• **Bone tumors** (Primary/Metastatic)<br>• **[[Paget's Disease of Bone\|Paget's disease]]**<br>• Fracture healing |
| **Cold Spot** | Light/White area (Decreased/Absent uptake) | Avascularity or lack of bone reaction. | • Early **[[Avascular necrosis]]** (e.g., Perthes' disease),<br>• **[[Multiple myeloma]]** (Purely lytic lesions often do not show up)<br>• Bone cysts |

**Clinical Implication:**
A **negative bone scan** (cold scan) essentially rules out osteomyelitis with a very high degree of certainty, whereas a positive scan is non-specific and requires correlation with clinical history.

---

### Clinical Indications

#### 1. Trauma and Fractures
*   **Stress Fractures**: These often do not show up on plain X-rays for weeks. A bone scan can reveal them very early due to the localized increase in bone turnover.
*   **Occult Fractures**: Useful for detecting fractures in complex bones like the scaphoid or pelvis when X-rays are equivocal.
*   ** battered baby syndrome**: Can reveal multiple fractures at different stages of healing.

#### 2. Infection (Osteomyelitis)
*   **Early Detection**: Plain X-rays may appear normal for the first 10–14 days of infection. A bone scan shows increased activity (hot spots) within **24–48 hours** of onset.
*   **Differentiation**: A radio-isotope bone scan may help distinguish a crisis episode in Sickle-cell disease (usually "cold") from infection (usually "hot").
*   **Chronic Infection**: Helps reveal hidden foci of inflammatory activity.

#### 3. Tumors and Metastasis
*   **Metastatic Bone Disease**: This is the most sensitive method for detecting "silent" metastatic deposits.
    *   It is used to screen the *entire* skeleton.
    *   Areas of increased activity are identified for further targeted X-ray examination.
*   **Primary Tumors**:
    *   **[[Osteoid Osteoma]]**: Shows an intense "hot spot" (nidus). The scan helps in intra-operative localization using a hand-held detector.
    *   **Skip Lesions**: Essential in [[Osteosarcoma]] to detect skip metastases within the same bone or distant bones.

#### 4. Metabolic and Vascular Disorders
*   **Avascular Necrosis (AVN)**: In the very early stages (ischemic phase), the femoral head may appear as a "cold spot" due to lack of blood supply. In the revascularization phase, it becomes a "hot spot" due to repair.
*   **Paget's Disease**: Shows intensely increased uptake, often involving the entire bone (expanded size).

---

### Advantages and Disadvantages

**Advantages:**
*   **High Sensitivity:** Can detect lesions with as little as 5% bone turnover change, whereas X-rays require 30-50% bone mineral loss to be visible.
*   **Whole Body Survey:** Can image the entire skeleton in one go, making it ideal for screening metastases.
*   **Early Detection:** Positive days or weeks before X-rays (e.g., stress fractures, osteomyelitis).

**Disadvantages:**
*   **Low Specificity:** It cannot easily distinguish between infection, tumor, or trauma (all appear as hot spots).
*   **Radiation Exposure:** Involves ionizing radiation, though usually less than a CT scan.
*   **Cost:** More expensive than plain X-rays (though cheaper than [[PET scan]]).

---

### Comparison with Other Modalities

| Modality | Bone Scan (Scintigraphy) | MRI | Plain X-ray |
| :--- | :--- | :--- | :--- |
| **Principle** | Metabolic activity (Osteoblastic) | Signal intensity (Hydrogen content/Water) | Bone density/Calcification |
| **Sensitivity** | Very High | Very High (Gold Standard) | Low (Early stages) |
| **Specificity** | Low | High (Can characterize tissue) | Moderate |
| **Best For** | Screening metastases, stress fractures, multifocal lesions | Soft tissue extension, marrow involvement, AVN, spinal cord | Initial evaluation, bony architecture, fractures |

**Clinical Note on Multiple Myeloma:**
Bone scans are generally **not** useful for screening Multiple Myeloma. Myeloma lesions are purely lytic (osteoclastic) with no reactive bone formation (osteoblastic). Therefore, they appear as "cold" spots or are missed entirely on a bone scan. A skeletal survey (X-ray) or PET-CT is preferred.

---

### Mnemonic for Indications of Bone Scan
**"MIST"**
*   **M** - Metastasis (Screening)
*   **I** - Infection (Osteomyelitis - early detection)
*   **S** - Stress Fractures (Shin splints vs fracture)
*   **T** - Tumors (Osteoid osteoma, Skip lesions)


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
