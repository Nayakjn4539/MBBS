---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 191
---

# Breast - Traumatic fat necrosis

# Traumatic Fat Necrosis of the Breast

### Definition
Traumatic fat necrosis is a benign inflammatory process of the breast adipose tissue that occurs in response to injury. It is clinically significant primarily because it can physically and radiologically mimic Carcinoma Breast, presenting as a hard, irregular lump with skin tethering.

### Aetiology and Risk Factors
The condition results from trauma to the fatty tissue of the breast.
*   **Accidental Trauma:** A direct blow to the breast (e.g., Seat belt injury, sports injury).
*   **Iatrogenic Trauma:**
    *   Previous breast surgery (e.g., Breast reduction, Lumpectomy, Mastectomy reconstruction).
    *   Needle biopsy.
    *   [[Breast - Radiotherapy|Radiotherapy]] to the breast.
*   **Idiopathic:** In a significant number of cases, patients **cannot recall** a specific history of trauma.
*   **Predisposing factors:** More common in obese women and women with large, pendulous breasts (macromastia) due to higher fat content.

---

### Pathophysiology
The sequence of events leads to the formation of a mass that can resemble malignancy:
1.  **Injury:** Trauma causes disruption of fat cells (adipocytes) and haemorrhage.
2.  **Saponification:** Damaged cells release fatty acids which combine with calcium to form **calcium soaps** (saponification).
3.  **Inflammation:** An aseptic chronic inflammatory reaction is triggered. Macrophages engulf the lipid debris (forming **Foamy histiocytes**).
4.  **Fibrosis:** Reparative phase leads to fibrosis and scar tissue formation.
5.  **Calcification:** Dystrophic calcification may occur within the fibrotic area.
6.  **Cyst Formation:** Alternatively, the necrotic fat may liquefy and become encapsulated by fibrous tissue, forming an **Oil cyst**.

> [!warning] Diagram Alert
> Pathogenesis flowchart showing Trauma -> Adipocyte rupture -> Fatty acid release -> Saponification -> Fibrosis/Calcification -> Hard Mass

---

### Clinical Features
The presentation can be alarming for the patient and the clinician due to its resemblance to cancer.

*   **Lump:** usually a discrete, firm to stony hard, irregular mass.
*   **Pain:** Can be painless or present as a tender lump (associated with Mastalgia).
*   **Skin Changes:**
    *   **Skin Tethering/Dimpling:** Fibrosis of the Ligaments of Cooper can cause skin retraction, mimicking the signs of malignancy.
    *   **Ecchymosis:** Bruising may be present if the trauma was recent.
    *   **Skin discoloration:** Occasionally, the overlying skin may look red or bruised.
*   **Nipple:** [[Nipple Disorders#Nipple Retraction|Nipple retraction]] is rare but possible if the necrosis is subareolar.

**Mnemonic for Clinical Features: FAT**
*   **F**irm/Hard mass (mimics cancer)
*   **A**ssociated with Trauma (sometimes)
*   **T**ethering of skin

---

### Diagnostic Workup
Due to its similarity to carcinoma, **[[Breast Carcinoma#Triple Assessment|Triple Assessment]]** is mandatory.

#### 1. Imaging
*   **Mammography:**
    *   May show a spiculated mass (mimicking malignancy).
    *   **Pathognomonic signs:** "Egg-shell" calcification (thin rim of calcium around an oil cyst) or coarse, dystrophic calcifications.
    *   Radiolucent Oil cysts.
*   **Ultrasound:**
    *   Appearance varies; can be hyperechoic (early) or hypoechoic with posterior shadowing (mimicking cancer).
    *   May show complex cystic masses (oil cysts) with internal echoes.
*   **MRI Breast:**
    *   Can help distinguish fat necrosis from recurrence in post-surgical patients.

#### 2. Pathology (The Gold Standard)
*   **Fine Needle Aspiration Cytology (FNAC):**
    *   Yields oily fluid or amorphous material.
    *   Smears show necrotic fat, foamy macrophages, and inflammatory cells.
*   **Core Needle Biopsy:**
    *   Often required to definitively rule out carcinoma if imaging is indeterminate.
    *   **Histology:** Shows necrotic adipose tissue, multinucleated giant cells, foamy histiocytes, fibrosis, and calcification.

---

### Differential Diagnosis
The most important differential is malignancy.

| Feature | Traumatic Fat Necrosis | Carcinoma Breast (Scirrhous) |
| :--- | :--- | :--- |
| **History** | Trauma (50% cases), Surgery | Risk factors (Age, Family Hx) |
| **Pain** | Often tender | Usually painless |
| **Consistency** | Firm to Hard | Stony Hard |
| **Margins** | Ill-defined or defined | Irregular/Ill-defined |
| **Skin/Nipple** | Tethering possible | Tethering/Retraction common |
| **Mammography** | Egg-shell calcification, Oil cyst | Microcalcifications, Spiculated mass |
| **Biopsy** | Foamy histiocytes, necrotic fat | Malignant ductal/lobular cells |

---

### Management

**1. Confirmed Diagnosis (Benign on Triple Assessment):**
*   **Reassurance:** If the diagnosis is unequivocally benign based on imaging and biopsy, no active treatment is required.
*   **Observation:** The mass usually resolves or becomes a small calcified nodule over time.
*   **Analgesia:** NSAIDs for pain relief if tender.

**2. Doubtful Diagnosis / Symptomatic:**
*   **Excision Biopsy:** If the mass grows, causes persistent anxiety, remains painful, or if malignancy cannot be absolutely excluded by needle biopsy, surgical excision is performed.
*   **Aspiration:** If an Oil cyst is present and causing discomfort, it can be aspirated.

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
