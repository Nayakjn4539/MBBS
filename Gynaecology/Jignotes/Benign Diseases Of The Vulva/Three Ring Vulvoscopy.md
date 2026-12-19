---
status: pending
tags: []
subject: Gynaecology
topic: Benign Diseases Of The Vulva
up: 208
---

# Three Ring Vulvoscopy

### Introduction
Vulvoscopy is the examination of the [[vulva]] using a colposcope or a magnifying glass. Due to the complex anatomy and skin folds of the vulva, lesions can be easily missed. The **Three Ring** approach is a systematic method used during vulvoscopy to ensure thorough inspection of the entire anogenital area. This is particularly useful when evaluating patients for [[Vulvar Intraepithelial Neoplasia#Vulvar Intraepithelial Neoplasia|Vulvar Intraepithelial Neoplasia]] (VIN), [[Human Papilloma Virus|Human Papillomavirus]] (HPV) lesions, or chronic [[Pruritus Vulva#Pruritus Vulvae|pruritus vulvae]].

---

### Procedure and Preparation

Unlike the cervix, the vulvar skin is keratinized (except for the vestibule), making the reaction to acetic acid slower and less distinct.

1.  **Preparation**: The patient is placed in the lithotomy position.
2.  **Application**: A soak of **3% to 5% acetic acid** is applied to the vulva.
3.  **Time Interval**: Gauze soaked in acetic acid must be left in place for **3–5 minutes** before inspection. This is critical because the keratinized epithelium takes longer to absorb the acid compared to the non-keratinized cervical epithelium.
4.  **Magnification**: Inspection is done using a colposcope or magnifying lens.

> [!warning] Diagram Alert
> Schematic drawing of the vulva divided into three concentric rings for examination

---

### The Three Rings of Examination

To ensure no skip lesions are missed, the examination is conducted in three distinct concentric zones or "rings":

#### 1. The Inner Ring (Vestibular Ring)
This area comprises the non-keratinized or lightly keratinized mucosa.
*   **Structures Included**:
    *   Vestibule
    *   Hymenal ring
    *   Urethral meatus
    *   Openings of the Bartholin glands and Skene glands
*   **Key Pathologies to Look For**: 
    *   Vestibular papillomatosis (often mistaken for warts but are normal variants).
    *   Inflammation (Vestibulitis).
    *   Aceto-white changes indicative of HPV/VIN.

#### 2. The Middle Ring (Labial Ring)
This area typically involves the mucosal and skin transition zones.
*   **Structures Included**:
    *   Labia minora (medial and lateral aspects)
    *   Clitoris and clitoral hood (prepuce)
    *   Interlabial sulci
*   **Significance**: The interlabial folds are common sites for "hiding" lesions like **condyloma acuminata** or hidden ulcers.

#### 3. The Outer Ring (Perineal/Cutaneous Ring)
This includes the keratinized hairy skin surrounding the genitalia.
*   **Structures Included**:
    *   Labia majora
    *   Mons pubis
    *   [[Perineum]]
    *   **Perianal region** (Crucial as HPV lesions often are multifocal and involve the perianal skin).
*   **Key Pathologies**:
    *   Lichen sclerosus (white, thin, parchment-like skin).
    *   Squamous cell hyperplasia (thickened skin).
    *   Extensive VIN or invasive carcinoma.

---

### Comparison of Findings: Normal vs. Abnormal

| Feature | Normal/Benign Variants | Pathological/Suspicious (Requires Biopsy) |
| :--- | :--- | :--- |
| **Color** | Pink (vestibule), Pigmented (labia) | **Acetowhite epithelium** (distinct white patches after acetic acid), Red ([[erythroplakia]]), Hyperpigmented (brown/black) |
| **Texture** | Smooth, Micropapillomatosis (symmetric, soft projections) | Rough, Verrucous (warty), Ulcerated, Hyperkeratotic (thick white plaques) |
| **Vascularity** | Fine, regular vessels | **Punctation**, Mosaicism (though less specific on vulva than cervix) |
| **Response to Acetic Acid** | No change or mild blanching | **Aceto-whitening** (indicates high nuclear density/VIN) |

---

### Indications for Vulvoscopy

*   **Abnormal Symptoms**: Chronic pruritus (itching), burning, or unexplained vulvar pain.
*   **Visible Lesions**: Evaluation of lumps, ulcers, or pigment changes noted during routine exam.
*   **Abnormal Screening**: History of high-grade [[Cervical Intraepithelial Neoplasia]] (CIN) or [[Vaginal Intraepithelial Neoplasia]] (VAIN), as the "field effect" of HPV can affect the entire lower genital tract.
*   **Biopsy Guidance**: To identify the most appropriate site for Toluidine blue test or direct biopsy.

### Important Considerations (Medical Note)

*   **Biopsy is Mandatory**: Visual inspection alone (even with acetic acid) is insufficient for diagnosis. Any suspicious lesion identified during the three-ring vulvoscopy must be biopsied to rule out invasive vulvar cancer.
*   **Limitations**: Acetic acid can cause stinging/burning; patient counseling is required.
*   **False Positives**: Trauma, inflammation, or infection can also appear acetowhite.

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
