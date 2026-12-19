---
status: pending
tags: []
subject: Gynaecology
topic: Palliative Care For Gynaecological Cancers
up: 316
---

# Brachytherapy

### Brachytherapy in Palliative Care for Gynaecological Cancers

**Brachytherapy** (from the Greek *brachys*, meaning "short") involves the placement of radioactive isotopes directly into or near the tumor. In the setting of **palliative care**, the primary goal shifts from curing the disease to alleviating distressing symptoms, improving the quality of life, and managing complications arising from advanced or recurrent gynaecological malignancies.

#### **Role and Mechanism**
*   **Mechanism:** Delivers a high dose of radiation to the target tissue (tumor) with a rapid dose fall-off, thereby sparing surrounding critical structures like the [[bladder]], rectum, and sigmoid colon.
*   **Palliative Goal:** To achieve rapid tumor shrinkage to control symptoms such as bleeding, discharge, and pain, particularly in patients who are not candidates for radical surgery or curative chemoradiation.

---

#### **Indications in Palliative Care**
Brachytherapy is indicated for symptom management in advanced [[Carcinoma of Cervix|cervical cancer]], [[vaginal cancer]], and recurrent [[endometrial cancer]].

*   **Hemostasis (Control of Bleeding):** 
    *   Vaginal bleeding is a common and distressing symptom in advanced cervical cancer.
    *   High-dose rate (HDR) brachytherapy is highly effective as a "hemostatic" treatment to arrest hemorrhage from fungating or ulcerative lesions.
*   **Control of Vaginal Discharge:**
    *   Reduces tumor bulk and necrosis, thereby decreasing foul-smelling vaginal discharge.
*   **Pain Relief:**
    *   Alleviates pelvic pain caused by tumor infiltration into adjacent tissues or nerve compression (e.g., sciatic pain).
*   **Local Tumor Control:**
    *   Used to treat vaginal vault recurrences following [[hysterectomy]] for endometrial cancer.
    *   Manages metastatic deposits in the vagina.

---

#### **Types of Brachytherapy**

| Feature | **Low-Dose Rate (LDR)** | **High-Dose Rate (HDR)** |
| :--- | :--- | :--- |
| **Dose Rate** | 0.4–2 Gy/hour | >12 Gy/hour |
| **Duration** | Source remains in place for days (requires hospitalization) | Source delivered in minutes (outpatient procedure) |
| **Source** | Usually Cesium-137 | Usually Iridium-192 or Cobalt-60 |
| **Staff Safety** | Radiation exposure risk to staff/visitors (requires isolation) | Minimal exposure to staff (remote afterloading) |
| **Patient Comfort** | Prolonged immobilization required | Shorter treatment time, less immobilization |
| **Usage** | Traditional method, decreasing use | Standard of care in modern oncology |

*Sources:,*

---

#### **Techniques and Applicators**

**1. Intracavitary Brachytherapy**
*   Most common method for cervical cancer and endometrial cancer.
*   **Applicators:**
    *   **Tandem and Ovoids (Fletcher-Suit):** A central tube (tandem) placed in the uterus and two colpostats (ovoids) placed in the vaginal fornices.
    *   **Ring Applicator:** Used when vaginal fornices are narrow.
    *   **Vaginal Cylinder:** Used for vaginal canal irradiation (e.g., post-hysterectomy vault recurrence).
*   > [!warning] Diagram Alert
> Drawing of Tandem and Ovoid applicator placement in the uterus and vagina relative to the bladder and rectum

**2. Interstitial Brachytherapy**
*   Used when the tumor anatomy is distorted, the vaginal fornices are obliterated, or for deep infiltration (e.g., lower vaginal involvement).
*   Involves inserting hollow needles or catheters directly into the tumor tissue through the perineum (Transperineal template).

---

#### **Dosimetry and Planning**

Precise planning is crucial to maximize tumor dose and minimize toxicity to organs at risk (OAR).

**The Manchester System (Point A and Point B)**
Although modern planning uses 3D imaging (CT/MRI), understanding Point A and B is essential for exams.

*   **Point A:** 
    *   Located **2 cm superior** to the external cervical os and **2 cm lateral** to the uterine canal (tandem).
    *   Represents the dose to the paracervical triangle, which contains the crossing of the uterine artery and the [[ureter]].
    *   Typical prescription point for curative intent (e.g., 80–85 Gy total dose). Palliative doses are lower and individualized.
*   **Point B:**
    *   Located **3 cm lateral to Point A** (or 5 cm lateral to the midline at the same level).
    *   Represents the dose to the obturator lymph nodes and the pelvic side wall.

**Imaging**
*   **CT/MRI:** Used to delineate the target volume (GTV) and organs at risk (bladder, rectum, sigmoid).
*   **Radiographs:** Orthogonal x-rays (AP and Lateral) verify applicator position.

---

#### **Complications**

In palliative settings, the benefit of symptom control must be weighed against the risk of complications.

**Acute Complications (Immediate/Days)**
*   **Perforation:** Uterine perforation by the tandem (risk increased with distorted anatomy or pyometra).
*   **Infection:** Exacerbation of [[pelvic inflammatory disease]] (PID) or pyometra.
*   **Bleeding:** Trauma during applicator insertion.
*   **Anesthetic Risks:** Associated with procedural sedation/anesthesia.

**Chronic/Late Complications (Months/Years)**
*   **Vaginal Stenosis/Shortening:** Due to fibrosis; impacts sexual function and pelvic exams.
*   **Radiation Cystitis:** Hematuria, urgency, frequency.
*   **Radiation Proctitis:** Diarrhea, rectal bleeding, tenesmus.
*   **Fistula Formation:** Vesicovaginal fistula or [[rectovaginal fistula]] (may occur due to tumor regression or radiation necrosis).

---

#### **Patient Care and Nursing Considerations**

*   **Preparation:** Bowel preparation (enema) to decompress the rectum; Foley catheter to drain the bladder (monitor urine output and keeps bladder away from radiation source).
*   **Procedure:** Often performed under spinal or general anesthesia for patient comfort during applicator placement.
*   **Post-Procedure:**
    *   Remove packing and catheter.
    *   Monitor for bleeding or fever.
    *   **Vaginal Dilation:** Advise patients to use vaginal dilators post-treatment to prevent stenosis.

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
