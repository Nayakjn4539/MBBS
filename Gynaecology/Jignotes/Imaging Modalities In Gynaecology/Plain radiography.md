---
status: pending
tags: []
subject: Gynaecology
topic: Imaging Modalities In Gynaecology
up: 321
---


# Plain Radiography in Gynecology

While advanced imaging techniques like [[ultrasonography]] (USG), [[magnetic resonance imaging]] (MRI), and [[Computed Tomographyscan|computed tomography]] (CT) have largely superseded plain radiography in modern gynecology, the plain X-ray still retains specific, limited indications. It is a non-invasive initial assessment tool in certain scenarios.

## Principles
Plain radiography relies on **ionizing radiation** to produce 2D images of body structures based on tissue density.
*   **Bone:** Appears white (radio-opaque).
*   **Air:** Appears black (radiolucent).
*   **Soft tissue/Fluid:** Appears varying shades of gray.

### Radiation Safety in Gynecology
*   **"Ten-Day Rule"**: To minimize the risk of accidental fetal irradiation, elective pelvic X-rays in women of reproductive age should be restricted to the **first 10 days** of the menstrual cycle (from the first day of menses).
*   **Pregnancy**: Plain X-rays are generally avoided in pregnancy unless absolutely necessary due to the risk of teratogenicity and carcinogenesis, particularly in the first trimester.

## Indications and Uses in Gynecology

Although limited, plain abdominal or pelvic radiographs are useful in the following specific conditions:

### 1. Detection of Intrauterine Contraceptive Devices (IUCD)
Plain X-ray is the primary modality when an Intrauterine Contraceptive Device (IUCD) is "lost" or not visible on clinical examination.
*   **Indication:** Missing IUCD thread on speculum examination.
*   **Mechanism:** Most IUCDs (like Copper T) are radio-opaque.
*   **Findings:**
    *   Verifies the presence of the device in the pelvis.
    *   **Extra-uterine translocation:** If the IUCD is seen far from the expected uterine position (confirmed by a uterine sound or concurrent ultrasound), it suggests perforation into the abdominal cavity (though CT/USG is better for localization).
*   **Procedure:** An anteroposterior (AP) view of the pelvis is usually sufficient.

### 2. Diagnosis of Dermoid Cysts (Mature Cystic Teratoma)
Benign cystic teratomas (dermoid cysts) often contain calcified or ossified elements derived from germ layers.
*   **Radiographic Sign:**
    *   **Teeth/Bone:** Calcifications resembling teeth or bone fragments are pathognomonic.
    *   **Rokitansky Protuberance:** A solid nodule projecting into the cyst cavity may be visualized if calcified.
    *   **Fat-Fluid Level:** Occasionally seen due to sebum content, though better visualized on CT/MRI.

### 3. Calcified Uterine Fibroids (Leiomyomas)
Long-standing uterine leiomyomas undergo degeneration, leading to calcification.
*   **Appearance:** "Popcorn" calcification appearance in the pelvis.
*   **Relevance:** Helps differentiate a solid pelvic mass in postmenopausal women.

### 4. Foreign Bodies
*   Detection of radio-opaque foreign bodies in the vagina or bladder (e.g., in children or psychiatric patients).
*   **Gossypiboma:** Detection of retained surgical sponges (if they contain a radio-opaque marker strip) post-operatively.

### 5. Bowel Obstruction
Gynecological malignancies (e.g., [[ovarian cancer]]) or post-operative adhesions can cause bowel obstruction.
*   **Findings (Erect Abdominal X-ray):**
    *   Multiple air-fluid levels.
    *   Dilated loops of bowel.
    *   Absence of gas in the rectum (complete obstruction).

### 6. Metastatic Work-up
*   **Chest X-ray (CXR):** Routine part of staging for gynecological malignancies (e.g., [[Carcinoma of Cervix|cervical cancer]], [[choriocarcinoma]]) to rule out pulmonary metastasis (Cannon ball opacities) and pleural effusion.
*   **Skeletal Survey:** To detect bony metastasis (rare in early stages but relevant in advanced disease).

### 7. Hysterosalpingography (HSG)
This is a specialized fluoroscopic examination using X-rays and contrast media, primarily used in infertility evaluation.
*   **Purpose:** To assess tubal patency and uterine cavity shape.
*   **Technique:** Radio-opaque contrast is injected into the cervix, and serial X-rays are taken.
*   **Findings:**
    *   **Tubal Blockage:** Contrast fails to spill into the peritoneal cavity.
    *   **Hydrosalpinx:** Dilated tubes.
    *   **Mullerian Anomalies:** Septate or bicornuate uterus.
    *   **Asherman’s Syndrome:** Honeycomb appearance or irregular filling defects.
    *   **Genital Tuberculosis:** Lead-pipe appearance of tubes.

> [!warning] Diagram Alert
> Image showing a plain X-ray of the pelvis with a Copper-T IUCD seen in the midline, and a separate image showing a 'popcorn' calcification characteristic of a calcified fibroid.

## Comparison with Other Modalities

| Feature | Plain Radiography | Ultrasonography (USG) | CT Scan | MRI |
| :--- | :--- | :--- | :--- | :--- |
| **Radiation** | Yes (Ionizing) | No (Sound waves) | Yes (High dose ionizing) | No (Magnetic fields) |
| **Cost** | Low | Low | Moderate | High |
| **Availability** | Ubiquitous | Widespread | Widespread | Limited in rural areas |
| **Soft Tissue Detail** | Poor | Good | Excellent | Superior |
| **Primary Use in Gyn** | "Lost" IUCD, Calcifications | Initial modality for pelvic masses/pain | Staging of CA, Lymphadenopathy | Adenomyosis, Fibroid mapping, Mullerican anomalies |

## Mnemonics
**Uses of X-ray in Gynae (C-D-I-F):**
*   **C** - Calcifications (Fibroids) / Chest X-ray (Metastasis)
*   **D** - Dermoid Cysts (Teeth/Bone)
*   **I** - IUCD (Lost thread)
*   **F** - Foreign Bodies / Fractures (Pelvic bone integrity)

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
