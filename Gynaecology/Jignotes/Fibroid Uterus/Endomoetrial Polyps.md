---
status: pending
tags: []
subject: Gynaecology
topic: Fibroid Uterus
up: 102
---

# Endomoetrial Polyps

### Endometrial Polyps

**Definition**
[[Endometrial polyps]] are localized overgrowths of the endometrium that project into the uterine cavity. They are formed by a proliferation of endometrial glands, stroma, and central blood vessels. They may be sessile (broad-based) or pedunculated (attached by a stalk).

---

### Etiology and Risk Factors
The exact cause is unknown, but they are known to be hormone-sensitive.
*   **Hyperestrogenism:** Polyps express both estrogen receptors and progesterone receptors.
*   **Tamoxifen Therapy:** Women taking Tamoxifen (used for breast cancer) have an increased risk of developing polyps, which also carry a higher risk of malignancy.
*   **Obesity:** Increases endogenous estrogen production.
*   **Age:** Most common in the perimenopausal and postmenopausal age groups.
*   **Hormone Replacement Therapy (HRT):** Unopposed estrogen stimulation.
*   **Hypertension**.

---

### Pathology
*   **Gross Appearance:**
    *   They appear as red or pink, soft, smooth, fragile masses hanging in the uterine cavity.
    *   They usually have a narrow base (pedunculated) but can be sessile.
    *   They can be single or multiple.
    *   Size varies from a few millimeters to centimeters; large polyps may protrude through the cervical os.
    *   Secondary changes like ulceration or hemorrhagic infarction may occur if the pedicle twists.
*   **Microscopic Appearance:**
    *   Composed of endometrial glands and stroma with a thick-walled central vascular channel.
    *   Most are histologically **adenomatous polyps**.
    *   Malignant change is rare (approx. 0.5% to 5%) but risk increases in postmenopausal women and those on Tamoxifen.

> [!warning] Diagram Alert
> Gross pathology of a uterus cut open showing a pedunculated endometrial polyp hanging from the fundus

---

### Clinical Features
Many polyps are asymptomatic and are incidental findings on ultrasound. When symptomatic, they present with:
1.  **Abnormal Uterine Bleeding (AUB):** The most common symptom.
    *   **Premenopausal:** Intermenstrual bleeding (metrorrhagia), [[heavy menstrual bleeding]] (menorrhagia), or premenstrual spotting.
    *   **Postmenopausal:** Postmenopausal bleeding (AUB-P).
2.  **Infertility:** They may interfere with implantation or sperm transport. Removal of polyps is associated with improved pregnancy rates.
3.  **Vaginal Discharge:** Rarely, large prolapsed polyps may cause discharge or bleeding on contact.
4.  **Pain:** Generally painless, but uterine colic (cramping) may occur if a large polyp attempts to extrude through the cervix.

---

### Diagnosis
Clinical examination is often difficult unless the polyp has prolapsed through the cervix. Diagnosis relies on imaging and direct visualization.

*   **Transvaginal Ultrasonography (TVS):**
    *   May show a thickened endometrial echo or a focal echogenic mass within the endometrial cavity.
    *   **Color Doppler:** Often reveals a single feeding vessel entering the polyp (Pedicle Artery Sign).
*   **Saline Infusion Sonography (SIS):**
    *   Superior to standard TVS. Saline distends the cavity, outlining the polyp and distinguishing it from diffuse hyperplasia or fibroids.
*   **Hysteroscopy:**
    *   **Gold Standard** for diagnosis.
    *   Allows direct visualization of the size, number, and location of polyps.
    *   Enables "See and Treat" (concurrent diagnosis and removal).
*   **Blind Dilation and Curettage (D&C):**
    *   **Not recommended** for diagnosis alone as the polyp is slippery and mobile; the curette may slide over it, missing the lesion entirely.
*   **Histopathology:**
    *   Essential for definitive diagnosis and to rule out endometrial carcinoma.

---

### Differential Diagnosis: Polyp vs. Submucous Fibroid
Distinguishing between an endometrial polyp and a submucous fibroid is crucial for management.

| Feature | Endometrial Polyp | Submucous Fibroid |
| :--- | :--- | :--- |
| **Origin** | Endometrium (Glands/Stroma) | Myometrium (Smooth Muscle) |
| **Consistency** | Soft | Firm/Hard |
| **Appearance (Hysteroscopy)** | Red/Pink, glistening, smooth | Pale/White, smooth contour |
| **Vascularity** | Single central feeder vessel | Peripheral/Capsular vessels |
| **Surface Vessels** | Usually absent | Prominent surface vessels |
| **Ultrasound** | Hyperechoic, moves with fluid (SIS) | Hypoechoic, acoustic shadowing |
| **Base** | Often pedunculated (narrow stalk) | Often sessile (broad base) |

---

### Management
Management depends on symptoms, menopausal status, and fertility desires.

#### 1. Expectant Management
*   Suitable for **small (<10 mm)**, **asymptomatic** polyps in **premenopausal** women.
*   Many small polyps regress spontaneously.

#### 2. Medical Management
*   Hormonal treatment (e.g., Progestogens, [[GnRH agonists]]) has a limited role. It may cause temporary regression but recurrence is high after cessation. It is generally not recommended as definitive therapy.

#### 3. Surgical Management
**Hysteroscopic Polypectomy** is the treatment of choice.

*   **Indications for Removal:**
    *   Symptomatic women (AUB, infertility).
    *   Postmenopausal women (higher malignancy risk).
    *   Polyps >1.5 cm in diameter.
    *   Multiple polyps.
    *   Polyps prolapsing through the cervix.
    *   Risk factors for malignancy (e.g., Tamoxifen use).

*   **Techniques:**
    *   **Blind Avulsion/Polyp Forceps:** Can be done for large pedunculated polyps but risks incomplete removal.
    *   **Hysteroscopic Resection:**
        *   Using grasping forceps, scissors, or bipolar electrodes.
        *   **Hysteroscopic Morcellator:** Mechanical removal, efficient for multiple polyps.
        *   **Resectoscope:** Used for broad-based or larger polyps.
    *   **Note:** The base of the polyp should be removed to prevent recurrence.

#### 4. Malignancy Management
*   If histopathology confirms endometrial carcinoma (rare), the patient requires staging and [[hysterectomy]] according to cancer protocols.

---

### Key Points Summary (Mnemonics)
*   **Risk Factors (PET):** **P**ostmenopausal/Obesity, **E**strogen (HRT), **T**amoxifen.
*   **Symptoms (BIB):** **B**leeding (AUB), **I**nfertility, **B**loody discharge.
*   **Management:** **Hysteroscopy** is King (Diagnosis + Treatment).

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
