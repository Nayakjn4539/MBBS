---
status: pending
tags: []
subject: Orthopaedics
topic: Bone Tumors
up: 121
---

# Bone Tumor Staging

### Bone Tumor Staging: The Enneking System

The **Enneking Staging System** (1980) is the standard system used for the surgical staging of musculoskeletal tumors. Unlike the TNM system used for carcinomas, the Enneking system prioritizes the histological grade and the anatomical setting (relationship to the surgical compartment) over the size of the tumor.

This system is crucial for planning the type of surgical resection required to achieve local control and improve survival.

#### Key Components of Enneking Staging (G-T-M System)

The system evaluates three specific factors to assign a stage:

1.  **Grade (G):** Histological aggressiveness.
    *   **G0:** Benign.
    *   **G1:** Low-grade malignancy (fewer mitoses, moderate differentiation, less risk of metastases).
    *   **G2:** High-grade malignancy (frequent mitoses, poor differentiation, high risk of metastases).
2.  **Site/Anatomic Extent (T):** Relationship to the anatomical compartment.
    *   **T0:** Intracapsular.
    *   **T1:** **Intracompartmental** (Lesion confined within a single anatomical compartment bounded by natural barriers like bone cortex, fascia, or cartilage).
    *   **T2:** **Extracompartmental** (Lesion has breached natural barriers and extended into surrounding soft tissues or adjacent compartments).
3.  **Metastasis (M):** Presence of distant spread.
    *   **M0:** No regional or distant metastasis.
    *   **M1:** Regional or distant metastasis present.

> [!warning] Diagram Alert
> Illustration showing the concept of Intracompartmental (T1) vs. Extracompartmental (T2) tumors

---

#### Staging of Benign Bone Tumors

Benign tumors are classified into three stages based on their biological activity and clinical behavior.

| Stage | Description | Characteristics | Treatment |
| :--- | :--- | :--- | :--- |
| **Stage 1** | **Latent** (Inactive) | • Static or heals spontaneously.<br>• Asymptomatic; often an incidental finding.<br>• Thick, mature capsule/rim. | Usually observation or simple intracapsular excision (curettage). |
| **Stage 2** | **Active** | • Growing lesion.<br>• Symptomatic (pain/swelling).<br>• Confined within the bone but has a thin capsule. | Marginal excision or Curettage (often extended curettage). |
| **Stage 3** | **Aggressive** | • Rapid growth.<br>• Breaches natural barriers (cortical perforation).<br>• Invades soft tissues.<br>• **Note:** Still histologically benign (no metastasis). | Wide excision (en-bloc resection) due to high recurrence rate with curettage. |

**Clinical Examples:**
*   Stage 1: [[Non-ossifying fibroma]].
*   Stage 2: [[Aneurysmal bone cyst]].
*   Stage 3: [[Giant cell tumor]] (Aggressive type).

---

#### Staging of Malignant Bone Tumors (Sarcomas)

Malignant tumors are staged using Roman numerals (I, II, III). The stage dictates the surgical margin required.

| Stage | Grade (G) | Site (T) | Metastasis (M) | Description | Recommended Surgery |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **IA** | Low (G1) | Intracompartmental (T1) | M0 | Low-grade, confined within bone. | Wide Excision |
| **IB** | Low (G1) | Extracompartmental (T2) | M0 | Low-grade, extended into soft tissue. | Wide Excision |
| **IIA** | High (G2) | Intracompartmental (T1) | M0 | High-grade, confined within bone. | Radical Excision (or Wide excision + Adjuvants) |
| **IIB** | High (G2) | Extracompartmental (T2) | M0 | High-grade, extended into soft tissue. | Radical Excision / Amputation (or Wide + Adjuvants) |
| **III** | Any G | Any T | **M1** | Any grade/site with **Metastasis**. | Palliative / Systemic Therapy + Surgery for local control |

**Clinical Implications:**
*   **Stage I:** Usually treated with **Wide Excision**. Amputation is rarely needed unless the functional result of excision is poor.
*   **Stage II:** These are high-grade lesions (e.g., [[Osteosarcoma]]). They require **Wide to Radical resection**. Limb salvage is preferred if a wide margin can be achieved without compromising neurovascular structures; otherwise, amputation is indicated.
*   **Stage III:** Prognosis is poor. Requires a multipronged approach: **Chemotherapy** + **Surgery** + **Radiotherapy**.

---

#### Surgical Margins Definitions

The Enneking system correlates the stage of the tumor with the required surgical margin to minimize recurrence.

1.  **Intralesional Margin:** The cut passes *through* the tumor (e.g., debulking or curettage). Leaves macroscopic or microscopic tumor behind. Suitable only for benign latent lesions.
2.  **Marginal Margin:** The dissection passes through the **pseudocapsule** (reactive zone) surrounding the tumor. Microscopic satellite lesions may be left behind. Suitable for benign active lesions.
3.  **Wide Margin:** The tumor is removed with a cuff of normal tissue completely surrounding it. The plane of dissection is through normal tissue, not touching the tumor or the reactive zone. Used for low-grade malignant and some aggressive benign tumors.
4.  **Radical Margin:** The entire compartment containing the tumor is removed (e.g., removal of the entire bone or muscle group). This offers the highest security against local recurrence.

> [!warning] Diagram Alert
> Concentric circles illustrating the tumor, reactive zone, and normal tissue, overlaying the lines of resection for Intralesional, Marginal, Wide, and Radical margins

**Important Note:**
Most malignant bone tumors (sarcomas) grow centripetally. They compress normal tissue to form a **pseudocapsule** or **reactive zone**. This zone contains inflammatory cells and neovasculature, but often contains microscopic tumor extensions called **satellite lesions**. Therefore, removing a malignant tumor through the pseudocapsule (Marginal excision) inevitably leaves tumor cells behind.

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
