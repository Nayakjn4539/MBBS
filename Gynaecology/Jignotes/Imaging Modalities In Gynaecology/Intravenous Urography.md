---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 324
---

# Intravenous Urography (IVU)

Intravenous Urography (IVU), historically referred to as Intravenous Pyelography (IVP), is a radiographic study of the renal parenchyma, pelvicalyceal system, ureters, and the urinary bladder. While largely replaced by [[Computed Tomographyscan|Computed Tomography]] (CT) and [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI) in modern practice, it remains a relevant investigation in specific gynecological scenarios, particularly in low-resource settings or for specific functional assessments.

### Principle
The procedure relies on the intravenous administration of an **iodinated contrast medium**. This medium is filtered by the [[Kidney]] and excreted through the urinary tract. Serial X-ray images are taken at specific time intervals to visualize the passage of the dye, providing both anatomical and functional information about the urinary system.

---

### Indications in Gynecology

Although cross-sectional imaging (CT/MRI) is superior, IVU retains utility in the following clinical scenarios:

*   **Cervical Cancer Staging:** To assess for Hydronephrosis or a non-functioning kidney.
*   **Pelvic Masses:** To evaluate the course of the [[Ureter]] and detect deviation or compression by large masses (e.g., large Fibroid, ovarian tumors).
*   **Postoperative Complications:** Evaluation of suspected **ureteric injury** or **fistula** formation following gynecological surgeries like [[Hysterectomy]].
*   **Genitourinary Fistula:** To localize the level of a [[Urinary tract fistulae#Ureterovaginal Fistula|Ureterovaginal fistula]] or Vesicovaginal fistula.
*   **Congenital Anomalies:** Detection of renal anomalies (e.g., Renal agenesis, pelvic kidney) often associated with **Müllerian agenesis** or anomalies.
*   **Endometriosis:** To assess for ureteral involvement in deep infiltrating [[Endometriosis]] (though CT Urogram/MRI is preferred).

### Contraindications
*   **Pregnancy:** Due to radiation exposure (relative contraindication; "One-shot pyelogram" may be used if absolutely necessary for stones).
*   **Renal Failure:** Increased risk of contrast-induced nephropathy.
*   **Contrast Allergy:** History of hypersensitivity to iodinated contrast media.
*   **Metformin Use:** Risk of [[Metabolic Acidosis|Lactic acidosis]] (must be withheld 48 hours post-procedure).

> [!warning] Diagram Alert
> serial x-ray films showing the phases of IVU: nephrogram phase, pyelogram phase, and cystogram phase showing the dye filling the bladder

---

### Role in Specific Gynecological Conditions

#### 1. Carcinoma Cervix (FIGO Staging)
IVU has historically been a critical component of the **FIGO staging system** for [[Carcinoma of Cervix|Cervical cancer]].
*   **Findings:** Presence of Hydronephrosis or a non-functioning kidney on IVU.
*   **Significance:** These findings automatically upstage the disease to **Stage IIIB**, even if the parametrial involvement does not extend to the pelvic sidewall clinically.
*   **Current Status:** While CT and MRI are now preferred for evaluating the urinary tract, IVU remains an accepted investigation where advanced imaging is unavailable.

#### 2. Ureteric Injury and Fistulas
*   **Diagnosis:** IVU is valuable in the delayed diagnosis of ureteric injuries presenting as flank pain or fever days after surgery.
*   **Findings:**
    *   **Extravasation of dye:** Indicates a leak or laceration.
    *   **Hydroureteronephrosis:** Indicates obstruction (e.g., accidental ligation).
    *   **Ureterovaginal Fistula:** Dye may be seen leaking towards the vagina, or mild hydronephrosis may be noted.

#### 3. Large Pelvic Masses
*   **Ureteric Deviation:** Benign masses usually displace the ureter laterally.
*   **Compression:** Large Uterine leiomyomas or ovarian cysts can compress the ureter at the pelvic brim, causing dilatation proximal to the mass.

---

### IVU in Pregnancy
Routine IVU is avoided due to fetal radiation exposure. A standard IVU may deliver >500 mrad to the fetus. However, in cases of suspected **urolithiasis** (kidney stones) causing intractable pain or sepsis where ultrasound is non-diagnostic:
*   **One-Shot Pyelogram:** A single radiograph is taken 15-30 minutes after contrast injection. This limits radiation dose while confirming obstruction or demonstrating the stone.

---

### Comparison: IVU vs. CT/MRI in Gynecology

| Feature | Intravenous Urography (IVU) | CT Urogram / MRI |
| :--- | :--- | :--- |
| **Primary Utility** | Visualization of the lumen of the urinary tract and functional excretion. | Comprehensive view of pelvic anatomy, soft tissues, and urinary tract. |
| **Radiation** | Moderate radiation exposure. | CT: High radiation; MRI: No radiation. |
| **Sensitivity** | Good for intraluminal lesions and obstruction. | Superior for extrinsic compression, lymphadenopathy, and staging malignancies. |
| **Role in Staging** | Traditionally used for Ca Cervix (Stage IIIB detection). | Preferred for accurate local and nodal staging. |
| **Contrast Risk** | Risk of nephrotoxicity/allergy. | CT: Risk exists; MRI: Gadolinium risk (Nephrogenic Systemic Fibrosis). |

---

### Mnemonics for Ureteral Obstruction Causes on IVU
**"PUBS"**
*   **P** - Pelvic mass (Fibroids, Ovarian cysts)
*   **U** - **U**terine artery ligation (Iatrogenic injury during hysterectomy)
*   **B** - Bladder cancer or Cervical cancer (Stage IIIB)
*   **S** - **S**tones (Calculi) or **S**urgical ligation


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
