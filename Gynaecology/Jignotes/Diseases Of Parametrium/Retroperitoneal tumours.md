---
status: pending
tags: []
subject: Gynaecology
topic: Diseases Of Parametrium
up: 193
---

# Retroperitoneal tumours

# Retroperitoneal Tumors [Context: Diseases of Parametrium]

Retroperitoneal tumors are neoplasms arising in the retroperitoneal space, an area bounded anteriorly by the posterior parietal peritoneum and posteriorly by the transversalis fascia. In the context of gynecology and diseases of the [[Pelvic Fascia#Parametrium|parametrium]], these tumors often present as a pelvic mass or a broad ligament swelling.

### Classification of Retroperitoneal Tumors

These tumors can be classified based on their tissue of origin or biological behavior.

**Table 1: Classification by Tissue Origin**

| Tissue of Origin | Benign Tumors | Malignant Tumors |
| :--- | :--- | :--- |
| **Mesodermal** | [[Lipoma]]<br>[[Leiomyoma]]<br>Fibroma | [[Liposarcoma]]<br>[[Leiomyosarcoma]]<br>Fibrosarcoma |
| **Neural** | Neurofibroma<br>Schwannoma<br>Ganglioneuroma | Malignant Schwannoma<br>Neuroblastoma |
| **Lymphatic** | Lymphangioma | [[Lymphoma]] (Hodgkin’s and Non-Hodgkin’s) |
| **Urogenital Remnants** | Cyst of Wolffian duct (Gartner’s duct cyst)<br>Cyst of Mullerian duct | Adenocarcinoma |
| **Uncertain Origin** | Benign teratoma | Malignant teratoma |

### Broad Ligament Leiomyoma (Parametrial Fibroid)

This is the most common benign tumor found in the parametrium/retroperitoneum in gynecological practice. It arises from the smooth muscle elements within the leaves of the broad ligament.

#### Types
1.  **True Broad Ligament Fibroid:**
    *   Arises primarily from the musculature of the uterine ligaments (round ligament, ovarian ligament) or smooth muscle of the broad ligament vessels.
    *   It remains separated from the uterus.
    *   **Anatomical Relations:** The [[ureter]] usually runs **medial** to the tumor.
2.  **Pseudo-Broad Ligament Fibroid:**
    *   Arises from the lateral wall of the [[uterus]] or cervix and expands outward between the layers of the broad ligament.
    *   It retains an attachment to the uterus.
    *   **Anatomical Relations:** The ureter is often displaced **laterally** and may cross over the tumor, posing a high risk of injury during surgery.

> [!warning] Diagram Alert
> Cross-section of the pelvis showing the uterus and broad ligament, distinguishing between a pedunculated subserosal fibroid and a true intraligamentary fibroid, highlighting the displacement of the ureter.

#### Clinical Features of Broad Ligament Tumors
*   **Asymptomatic:** Small tumors are often incidental findings.
*   **Displacement of Uterus:** The uterus is pushed to the *opposite* side.
*   **Pressure Symptoms:**
    *   **Ureteric Compression:** Leading to hydroureter and hydronephrosis.
    *   **Pelvic Vein Compression:** Causing edema of the lower limbs or vulvar varicosities.
    *   **Nerve Compression:** Pain radiating down the leg (obturator or sciatic nerve involvement).
*   **Menstrual Changes:** Unlike uterine fibroids, true broad ligament fibroids usually do not cause menorrhagia unless associated with uterine fibroids.

### Diagnostic Evaluation

#### Imaging Modalities
1.  **Ultrasonography (USG):**
    *   First-line modality.
    *    Differentiates solid from cystic masses.
    *   Can often identify the separate nature of the mass from the uterus and ovary.
    *   **"Split Sign":** A layer of fat may be visualized between the mass and the uterus/ovary, suggesting a retroperitoneal origin.
2.  **Computed Tomography ([[Computed Tomographyscan|CT Scan]]):**
    *   Useful for evaluating the extent of the tumor.
    *   Identifies calcifications (common in teratomas or old fibroids) and fat content (lipomas).
    *   Assesses lymph node involvement.
3.  **Magnetic Resonance Imaging ([[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]]):**
    *   **Gold Standard** for soft tissue characterization.
    *   Excellent for delineating the anatomy of the ureter and major vessels in relation to the tumor.
    *   Distinguishes between leiomyomas (low signal intensity on T2) and sarcomas (heterogeneous high signal).

#### Differential Diagnosis
*   Ovarian neoplasms (especially ligamentous or pedunculated).
*   Pedunculated subserosal fibroid.
*   Tubo-ovarian mass (Inflammatory).
*   Pelvic kidney.
*   Anterior sacral meningocele (rare retroperitoneal tumor).
*   Parametrial extension of [[Carcinoma of Cervix|Cervical cancer]] or [[Endometrial cancer]].

### Management

#### Surgical Management
Surgery is the treatment of choice for resectable retroperitoneal tumors, especially symptomatic broad ligament fibroids or suspected malignancies.

**Key Surgical Principles:**
1.  **Preoperative Imaging:** Essential to map the course of the ureter. An **Intravenous Pyelogram (IVP)** or CT-Urogram may be indicated.
2.  **Incision:** A midline vertical incision is often preferred for large retroperitoneal masses to allow adequate exposure.
3.  **Identification of Ureter:**
    *   The most critical step is identifying the ureter to prevent iatrogenic injury.
    *   In pseudo-broad ligament fibroids, the ureter may be riding *over* the tumor.
    *   The peritoneum must be incised, and the tumor enucleated carefully.
4.  **Vascular Control:**
    *   Retroperitoneal tumors are often vascular.
    *   Care must be taken to avoid injury to the internal iliac vessels.
5.  **Hysterectomy:** May be required if the tumor is a pseudo-broad ligament fibroid inseparable from the uterus.

#### Management of Malignant Tumors
*   **Sarcomas:** Radical excision is required. Adjuvant radiation or chemotherapy has limited benefit but is used in high-grade lesions.
*   **Lymphomas:** Treated primarily with **Chemotherapy** and **Radiotherapy**. Surgery is usually limited to biopsy for diagnosis.

### Complications
*   **Torsion:** Rare in retroperitoneal masses due to restricted space, but possible in pedunculated variants.
*   **Degeneration:** Red degeneration or hyaline degeneration (in leiomyomas).
*   **Malignant Changes:** Rare transformation of benign leiomyoma to Leiomyosarcoma (0.2–0.5% risk).
*   **Obstructed Labor:** A large retroperitoneal tumor can prevent the descent of the fetal head.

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
