---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 330
---

# Magnetic Resonance Imaging

### Magnetic Resonance Imaging (MRI) in Gynecology

[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] is a non-invasive imaging modality that utilizes powerful magnets and radio waves to construct detailed images of the body in multiple planes (axial, sagittal, coronal). It is superior to [[ultrasonography]] and [[Computed Tomographyscan|computed tomography]] for soft tissue resolution, making it an invaluable tool for evaluating complex gynecologic pathologies.

#### Principle and Physics
*   **Mechanism:** MRI relies on the magnetic properties of hydrogen nuclei (protons) within tissue water and fat.
    *   A powerful magnetic field aligns the protons.
    *   **Radiofrequency pulses** are applied to deflect the magnetic vector.
    *   When the pulse is turned off, protons return to their resting state (relaxation), emitting radio signals detected by coils.
*   **Tissue Characterization:**
    *   **T1-weighted images:** Excellent for anatomical detail. Fluid appears dark; fat appears bright. Useful for detecting fat and hemorrhage.
    *   **T2-weighted images:** Excellent for pathology detection. Fluid appears bright (hyperintense). The "junctional zone" of the uterus is best visualized here.

**Mnemonic for MRI Weighting:**
**WW 2** -> **W**ater is **W**hite in **T2**

#### Advantages and Disadvantages

| **Advantages** | **Disadvantages** |
| :--- | :--- |
| **Superior soft tissue contrast:** Unmatched delineation of pelvic structures. | **High cost:** Significantly more expensive than ultrasound. |
| **Multiplanar imaging:** Can slice images in any plane. | **Availability:** May not be available in all centers. |
| **No ionizing radiation:** Safe for reproductive-age women and pregnant patients (after 1st trimester). | **Time-consuming:** Longer acquisition time compared to CT; motion artifact issues. |
| **Tissue characterization:** Can distinguish blood, fat, and fluid. | **Claustrophobia:** Significant issue for some patients. |
| **Large Field of View:** Visualizes the entire pelvis and abdomen. | **Contraindications:** Cardiac pacemakers, cochlear implants, certain metallic clips. |

#### Clinical Applications in Gynecology

MRI is rarely the first-line investigation but is the **modality of choice** for problem-solving when ultrasound is indeterminate.

**1. Uterine Pathology**
*   **Leiomyoma (Fibroids):**
    *   **Mapping:** Most accurate modality for mapping the size, number, and precise location (submucosal vs. intramural) prior to [[Myomectomy#Myomectomy|myomectomy]] or [[uterine artery embolization]].
    *   **differentiation:** Accurately differentiates a pedunculated fibroid from an adnexal mass.
    *   **Degeneration:** Can identify red degeneration or cystic changes.
*   **Adenomyosis:**
    *   MRI is highly accurate for diagnosis.
    *   **Diagnostic Feature:** Thickening of the junctional zone >12 mm on T2-weighted images.
    *   Differentiation: Distinguishes focal [[adenomyosis]] from [[leiomyoma]], which is crucial for surgical planning.

> [!warning] Diagram Alert
> MRI pelvis sagittal view showing thickened junctional zone characteristic of adenomyosis vs well-circumscribed fibroid

**2. Congenital Müllerian Anomalies**
MRI is the **gold standard** for evaluating Müllerian duct anomalies due to its ability to visualize the uterine external contour.
*   **Uterine Didelphys vs. Septate Uterus:** Differentiates these by visualizing the fundal contour (cleft in didelphys vs. flat/convex in septate).
*   **Obstructive Anomalies:** Excellent for diagnosing vaginal septum, hematocolpos, and hematometra.
*   **Renal Anomalies:** Can simultaneously evaluate for associated renal agenesis (OHVIRA syndrome).

**3. Endometriosis**
*   **Deep Infiltrating Endometriosis (DIE):** MRI is the modality of choice for mapping deep nodules in the rectovaginal septum, uterosacral ligaments, bowel, and bladder.
*   **Endometrioma:** appearing as high signal intensity on T1 (due to blood) and "shading" on T2.

**4. Gynecologic Oncology (Staging)**
*   **Cervical Cancer:**
    *   **Modality of choice** for local staging.
    *   Accurately assesses tumor size, stromal invasion, and extension into the [[Pelvic Fascia#Parametrium|parametrium]] (Stage IIB).
    *   Evaluates lymph node metastasis.
*   **Endometrial Cancer:**
    *   Assesses the depth of myometrial invasion and cervical stromal involvement, which dictates the extent of surgery (lymphadenectomy).
*   **Ovarian Cancer:**
    *   Used to characterize indeterminate adnexal masses seen on ultrasound (e.g., distinguishing solid malignant components from benign features).

**5. Pelvic Floor Disorders**
*   **Dynamic MRI:** Evaluates pelvic organ prolapse and defects in the levator ani muscle or [[Pelvic Cellular tissue#Endopelvic Fascia|endopelvic fascia]].
*   Useful for visualizing enterocele and complex prolapse.

**6. Breast Imaging**
*   **Screening:** Recommended for high-risk women (e.g., BRCA gene mutation carriers).
*   **Implants:** Best modality to detect silicone breast implant rupture (linguine sign).
*   **Occult disease:** Detecting primary breast cancer in patients with axillary nodal metastases.

#### Safety and Contrast Agents

*   **Gadolinium:** A paramagnetic contrast agent used to enhance images.
    *   **Mechanism:** Shortens T1 relaxation time, making vascular structures bright.
    *   **Risks:** Nephrogenic Systemic Fibrosis (NSF) in patients with severe [[Acute renal failure|renal failure]] (GFR <30 mL/min). Contraindicated in these patients.
*   **Pregnancy:**
    *   MRI is generally considered safe after the first trimester.
    *   **Gadolinium in Pregnancy:** Crosses the placenta. It is generally **avoided** unless there is an overwhelming maternal indication where benefits outweigh fetal risks.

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
