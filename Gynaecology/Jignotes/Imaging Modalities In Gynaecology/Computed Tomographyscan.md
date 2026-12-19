---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 329
---

# Computed Tomographyscan

### Computed Tomography (CT) Scan in Gynecology

[[Computed Tomographyscan|Computed Tomography]] (CT) uses ionizing radiation to produce cross-sectional images of the body. While [[Ultrasonography]] (USG) is the primary screening modality in gynecology, CT serves as a crucial problem-solving tool, particularly for staging malignancies, evaluating complex masses, and detecting metastases.

#### Mechanism and Utility
*   **Principle:** Uses X-rays to create detailed cross-sectional images.
*   **Contrast:** Often performed with intravenous and/or oral contrast to enhance visualization of vessels, ureters, and bowel loops.
*   **Status:** It is an excellent staging investigation for gynecological cancers but is seldom indicated as a primary diagnostic procedure for pelvic masses.

#### Clinical Applications in Gynecology

Computed Tomography is extensively used for both benign and malignant gynecological conditions.

**Table: Applications of CT in Gynecology**

| Category | Specific Indications/Findings |
| :--- | :--- |
| **Gynecological Malignancies** | • **Staging:** Evaluation of extent of disease.<br>• **Ascites:** Detection of fluid.<br>• **Metastasis:** Liver and spleen metastasis, Omental Thickening ("Omental Cake"), peritoneal implants.<br>• **Lymph Nodes:** Detection of Retroperitoneal Lymphadenopathy (nodes > 1.5–2 cm).<br>• **Urinary Tract:** Hydroureteronephrosis due to obstruction.<br>• **Bowel:** Bowel involvement or obstruction.<br>• **Chest:** Subdiaphragmatic disease, pulmonary metastasis. |
| **Benign Diseases** | • **Infection:** Intraperitoneal Abscess, [[Tubo-ovarian Abscess]].<br>• **Adnexal Masses:** [[Dermoid Cyst]] (identifies calcifications/teeth/fat).<br>• **Vascular:** Pelvic Vein Thrombosis (e.g., ovarian vein thrombosis).<br>• **Post-operative:** Complications like hematoma, abscess, or ileus. |

---

#### Role in Specific Gynecological Malignancies

**1. Cervical Cancer**,,
*   **Staging:** While FIGO staging is primarily clinical, CT is useful for planning treatment.
*   **Lymph Nodes:** Useful for visualizing enlarged Pelvic Lymph Nodes and Para-aortic Lymph Nodes.
*   **Distant Metastasis:** Detects liver metastasis, urinary tract obstruction, and skeletal metastasis.
*   **Limitation:** Poor at assessing local parametrial infiltration compared to [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI). It cannot accurately assess the primary lesion size or local extension to the uterine corpus/vagina as effectively as MRI.

**2. Ovarian Cancer**,,
*   **Diagnosis & Staging:** Used to evaluate the extent of the primary tumor and metastatic disease.
*   **Findings:**
    *   **Mass:** Characterizes solid vs cystic components, though USG is primary.
    *   **Metastasis:** Detects [[Ascites]], Omental Caking, and peritoneal implants.
    *   **Organ Involvement:** Excludes metastasis from stomach (Krukenberg tumor), colon, or pancreas.
    *   **Lymph Nodes:** Evaluates retroperitoneal lymphadenopathy.

**3. Gestational Trophoblastic Neoplasia (GTN)**,
*   **Metastatic Workup:** CT of the chest is superior to chest X-ray for detecting pulmonary micrometastases.
*   **Brain/Abdomen:** CT of the brain and abdominopelvic region is used to screen for distant metastases in high-risk [[Choriocarcinoma]].

**4. Endometrial Cancer**
*   **Advanced Disease:** Used to detect lymph node metastasis, liver involvement, or distant spread.
*   **Limitation:** MRI is superior for assessing the depth of Myometrial Invasion and cervical extension.

---

#### Role in Benign Conditions

**1. Adnexal Masses**
*   **Dermoid Cysts (Mature Cystic Teratoma):** CT can definitively identify fat content, teeth, or calcifications within the mass.
*   **Calcifications:** abdominal radiography or CT may reveal psammoma bodies associated with papillary serous cystadenoma or calcified Uterine Fibroids.

**2. Pelvic Inflammatory Disease (PID)**
*   **Abscess:** Useful when USG is inconclusive or to evaluate the extent of a Tubo-ovarian Abscess (TOA) or intraperitoneal abscess.
*   **Complications:** Can identify bowel obstruction or ileus associated with severe inflammation.

**3. Post-operative Complications**,,
*   **Fever:** Evaluation of persistent post-operative fever to rule out intra-abdominal abscess or hematoma.
*   **Ileus vs Obstruction:** Differentiates between adynamic Ileus and mechanical bowel obstruction.
*   **Pulmonary Embolism:** **Spiral CT** (CT Pulmonary Angiography) is the diagnostic modality of choice for suspected Pulmonary Embolism presenting with chest pain/dyspnea.

**4. Urological Assessment**
*   Demonstrates ureteral deviation, compression, or dilation caused by large pelvic masses (e.g., large fibroids).

---

#### Comparison with Other Modalities

| Feature | **Ultrasound (USG)** | **Computed Tomography (CT)** | **Magnetic Resonance Imaging (MRI)** |
| :--- | :--- | :--- | :--- |
| **Primary Use** | First-line screening, ovarian morphology | Staging malignancies, lymph nodes, calcifications | Soft tissue differentiation, local staging, adenomyosis |
| **Soft Tissue Contrast** | Good | Moderate | Excellent (Superior to CT) |
| **Radiation** | None | **High Ionizing Radiation** | None |
| **Best For** | Cystic vs Solid differentiation, Fetal imaging | Lymph nodes, Omental cake, Teeth/Bone, Abscess | [[Adenomyosis]], Myometrial invasion, Parametrial spread |
| **Availability** | High | High | Moderate/Low |

---

#### Disadvantages and Contraindications

1.  **Ionizing Radiation:** CT involves significant radiation exposure, making it less desirable in young women and pregnant patients unless absolutely necessary.
2.  **Poor Soft Tissue Contrast:** Inferior to MRI for differentiating soft tissues within the pelvis (e.g., distinguishing endometrial cavity from myometrium).
3.  **Contrast Nephrotoxicity:** Iodinated contrast agents are contraindicated in patients with [[Acute renal failure|Renal Failure]] or contrast allergy.

#### CT in Pregnancy (Special Consideration)
*   **Risk:** Radiation exposure to the fetus.
*   **Indications:** Used only when benefits outweigh risks, such as in suspected Appendicitis (if USG/MRI inconclusive), Pulmonary Embolism (CTPA), or severe trauma.
*   **Pelvimetry:** CT pelvimetry can be used to assess pelvic capacity (e.g., for breech delivery) with low-dose techniques.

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
