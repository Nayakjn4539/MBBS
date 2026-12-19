---
status: pending
tags: []
subject: Gynaecology
topic: Carcinoma Cervix
up: 272
---

# Cryosurgery

### Cryosurgery in Cervical Pathology

**Cryosurgery** (also known as Cryotherapy or Cryocautery) is a therapeutic procedure involving the destruction of tissue by application of extreme cold. In the context of cervical pathology, it is widely used for treating pre-invasive lesions and specific benign conditions, as well as for palliation in advanced malignancy.

#### Principle and Mechanism of Action
The fundamental principle involves freezing the tissue to a temperature below –60°C. This extreme cold causes cellular death through the following mechanisms:
*   **Intracellular Crystallization:** Rapid freezing leads to the crystallization of intracellular water.
*   **Cellular Dehydration:** The process induces hyperosmolarity and severe dehydration of the cell.
*   **Thermal Shock:** Structural damage to the cell membrane and organelles occurs, leading to necrosis.
*   **Vascular Stasis:** Microthrombosis in the capillaries leads to ischemic necrosis of the tissue.

The application of the cryoprobe typically freezes the cervical tissue to a depth of approximately **3–5 mm**, which is sufficient to destroy the transformation zone where [[Cervical Intraepithelial Neoplasia]] (CIN) arises.

#### Refrigerants Used
The expansion of compressed gas through a narrow orifice (Joule-Thomson effect) creates the freezing effect at the probe tip. Commonly used gases include:
*   **Carbon Dioxide ($CO_2$)**: Most widely used.
*   **Nitrous Oxide ($N_2O$)**
*   **Liquid Nitrogen**

#### Indications
Cryosurgery is indicated for both benign, pre-malignant, and specific malignant scenarios:

**1. Pre-invasive and Benign Lesions**
*   **Cervical Intraepithelial Neoplasia (CIN):** Ideal for low-grade lesions ([[Cervical Dysplasias|CIN 1]]) and localized, small high-grade lesions where the entire lesion can be covered by the probe.
*   **Cervical Ectopy (Erosion):** Used for symptomatic relief (discharge or contact bleeding).
*   **[[Chronic Cervicitis]]:** To destroy the inflamed tissue and promote re-epithelialization.
*   **[[Condyloma Acuminata]]:** Can be used for cervical or vulvar warts.
*   **[[Leukoplakia]]**.

**2. Malignant (Palliative)**
*   **Advanced Carcinoma Cervix:** Used as a palliative measure to arrest hemorrhage from a fungating, bleeding tumor.
*   **Recurrent Vulvar Carcinoma:** Palliative control for large fungating lesions.

#### Contraindications
Cryosurgery should **not** be performed in the following situations:
*   **Pregnancy:** Due to vascularity and risk to pregnancy.
*   **Active Pelvic Infection:** Severe [[Pelvic Inflammatory Disease]] (PID) or active cervicitis (treat infection first).
*   **Menstruation:** Obscures view and increases infection risk.
*   **Suspected Invasive Cancer (Curative intent):** Cryosurgery does not provide a tissue specimen for histology; therefore, invasive cancer must be ruled out by biopsy *before* ablative therapy.
*   **Lesion Extension:** If the lesion extends into the Endocervical Canal (cannot be visualized or reached by the probe).
*   **Positive Endocervical Curettage (ECC):** Indicates disease inside the canal.
*   **Large Lesions:** Lesions > 2 cm or those not fully covered by the probe.

#### Prerequisites for Procedure
Before proceeding with cryosurgery for pre-invasive lesions:
1.  **Histological Confirmation:** A biopsy must confirm CIN and rule out invasive cancer.
2.  **Colposcopy:** To delineate the extent of the lesion and ensure it does not extend into the endocervical canal.
3.  **Pap Smear:** Should correlate with biopsy findings.

#### Procedure Technique
The procedure is typically performed in an outpatient setting without the need for anesthesia.

> [!warning] Diagram Alert
> Illustration showing the cryoprobe tip applied to the cervix with an ice ball formation extending beyond the lesion margins

1.  **Patient Position:** Lithotomy position.
2.  **Preparation:** No specific prep needed. Usually done post-menses (to ensure non-pregnant status and allow healing time before next menses).
3.  **Visualization:** A Cusco’s speculum or Graves speculum is inserted to expose the cervix.
4.  **Probe Selection:** A probe tip that covers the entire lesion is selected. Moistening the cervix with saline/jelly ensures better thermal conductivity.
5.  **Freeze-Thaw-Freeze Cycle:**
    *   **Step 1 (Freeze):** The probe is applied, and the gas is triggered. An "ice ball" forms, extending 4–5 mm laterally beyond the edge of the probe. This usually takes **3 minutes**.
    *   **Step 2 (Thaw):** Allow partial thawing for **5 minutes**. This is crucial as rapid thawing can preserve cells; slow thawing enhances cell destruction.
    *   **Step 3 (Freeze):** Repeat freezing for another **3 minutes**.
    *   *Note:* This double-freeze technique is more effective than a single freeze.
6.  **Removal:** The probe is defrosted before removal to prevent tearing the tissue (if it is stuck to the cervix).

#### Post-Procedure Course and Healing
*   **Healing Timeline:** Necrosis occurs immediately, followed by sloughing. Complete re-epithelialization takes **6 to 10 weeks**.
*   **Discharge:** The patient will experience a profuse, watery, and sometimes malodorous vaginal discharge for 2–4 weeks due to tissue sloughing.
*   **Instructions:**
    *   Use sanitary pads (not tampons).
    *   Abstain from sexual intercourse for 3–4 weeks.
    *   Report fever or foul-smelling purulent discharge (signs of infection).

#### Complications
**Immediate:**
*   Uterine cramping (mild).
*   Vasovagal reaction (flushing, dizziness).

**Delayed:**
*   **Profuse Vaginal Discharge:** The most common side effect.
*   Infection (rare).
*   Secondary Hemorrhage (rare).

**Late:**
*   **Cervical Stenosis:** Rare, but can occur if the canal is aggressively frozen.
*   Infertility (due to stenosis or alteration of cervical mucus).
*   Moving of the Squamocolumnar Junction (SCJ) into the canal, making future colposcopy difficult.

#### Advantages vs. Disadvantages

| **Advantages** | **Disadvantages** |
| :--- | :--- |
| Simple, outpatient procedure | No tissue sample for histopathology (ablative) |
| No anesthesia required | Cannot treat endocervical lesions |
| Less bleeding compared to conization | High failure rate for large lesions |
| Low cost | Copious vaginal discharge post-op |
| Low risk of cervical incompetence | SCJ may recede into the canal |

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
