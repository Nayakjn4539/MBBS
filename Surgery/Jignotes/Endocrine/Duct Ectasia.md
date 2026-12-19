---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 194
---


# Duct Ectasia of the Breast

### Definition and Overview
**Duct ectasia** (also known as **Periductal mastitis** or **Plasma cell mastitis**) is a benign breast condition characterized by the dilatation of the major **lactiferous ducts** in the subareolar region. It involves the accumulation of secretions, leading to periductal inflammation and fibrosis.

*   **Nature:** Benign; it is an involutional change but can become symptomatic.
*   **Target Demographic:** Commonly affects perimenopausal and postmenopausal women (usually >40 years).
*   **Key Association:** There is a very strong association with **smoking**.

### Aetiology and Risk Factors
The exact cause is debated, but it is viewed as a spectrum of conditions involving duct dilation and inflammation.
*   **Smoking**: This is the most significant risk factor. Chemicals in tobacco smoke damage the ductal epithelium and predispose to anaerobic bacterial infection.
*   **Vitamin A Deficiency**: Proposed as a factor affecting epithelial integrity.
*   **Hormonal Changes**: Involutional changes related to menopause (Relaxation of periductal connective tissue).

### Pathophysiology
The disease process generally follows this sequence:
1.  **Dilation**: The major ducts behind the nipple dilate.
2.  **Stasis**: Debris and secretions (pasty/creamy) accumulate within the ducts.
3.  **Leakage**: The duct walls eventually rupture or become permeable, allowing lipid-rich secretions to leak into the surrounding stroma.
4.  **Inflammation**: This leakage provokes a chronic inflammatory reaction characterized by **plasma cell** infiltration (hence the term **plasma cell mastitis**).
5.  **Fibrosis**: Healing leads to fibrosis and scar tissue formation, which pulls on the nipple.

### Clinical Features
The presentation can mimic **[[breast carcinoma]]**, making accurate diagnosis essential.

| Feature | Characteristics in Duct Ectasia |
| :--- | :--- |
| **Nipple Discharge** | • Multicoloured: Often thick, creamy, green, black, or dirty white.<br>• Often bilateral and from multiple ducts.<br>• Blood-stained discharge can occur (usually due to infection/granulation tissue). |
| **[[Nipple Disorders#Nipple Retraction\|Nipple Retraction]]** | • **Slit-like retraction**: The fibrosis shortens the ducts, pulling the nipple inward. The slit is typically transverse.<br>• This differs from the circumferential retraction seen in cancer. |
| **Pain (Mastalgia)** | • Burning, itching, or drawing sensation around the nipple.<br>• Usually non-cyclical. |
| **Subareolar Mass** | • An inflammatory mass may form due to periductal mastitis.<br>• Usually tender (unlike the hard, non-tender mass of cancer). |
| **Abscess/Fistula** | • Recurrent **subareolar abscess**.<br>• **Mammary duct fistula** (or **Zuska-Atkins disease**): A sinus tract appearing at the margin of the areola. |

> [!warning] Diagram Alert
> Drawing showing the cross section of a breast with dilated ducts beneath the nipple, accumulation of debris, and slit-like inversion of the nipple

### Differential Diagnosis: Duct Ectasia vs. Carcinoma Breast
Differentiating between these two is a classic clinical and exam question.

| Feature | Duct Ectasia | Carcinoma Breast |
| :--- | :--- | :--- |
| **Nipple Retraction** | **Slit-like** (transverse) | Circumferential (points towards tumor) |
| **Discharge** | Thick, multicoloured (Green/Black) | Serous or bloody (bright red) |
| **Discharge Origin** | Multiple ducts | Usually single duct |
| **Mass** | Tender, diffuse, subareolar | Hard, irregular, non-tender |
| **Nodes** | Tender, soft (reactive) | Hard, non-tender, matted |

### Investigations
The "Triple Assessment" approach is used to rule out malignancy.

**1. Imaging**
*   **Mammography**:
    *   May show dilated ducts behind the nipple.
    *   **Typical finding**: Coarse, ring-like, or "rod-like" calcifications (secretory calcifications) pointing toward the nipple.
    *   Shadowing from the inflammatory mass may mimic cancer.
*   **Ultrasound (USG)**:
    *   Shows dilated, fluid-filled ducts with internal debris.
*   **Ductoscopy**: Direct visualization of the ductal lumen (less common).

**2. Cytology/Histology**
*   **Discharge Cytology**: Shows amorphous material, debris, and numerous foam cells.
*   **FNAC (Fine Needle Aspiration Cytology)**: If a mass is present, FNAC helps rule out cancer. It typically shows inflammatory cells (plasma cells, lymphocytes) and lipid-laden macrophages.

### Management
Management depends on the severity of symptoms and exclusion of cancer.

#### 1. Conservative Management
Most mild cases require no surgery.
*   **Reassurance**: Once cancer is excluded.
*   **Lifestyle Modification**: **Cessation of smoking** is crucial to prevent recurrence and aid healing.
*   **Nipple Care**: Cleaning secretions to prevent blockage.
*   **Antibiotics**: Used during acute phases of periductal mastitis (e.g., Co-amoxiclav + [[Metronidazole]] for anaerobic coverage).

#### 2. Surgical Management
Surgery is indicated for persistent troublesome discharge, recurrent abscesses/fistulas, or when malignancy cannot be ruled out.

*   **Microdochectomy**:
    *   **Indication**: Discharge from a **single** duct.
    *   **Procedure**: A lacrimal probe is inserted into the discharging duct, and the specific duct and its lobule are excised.
*   **Total Duct Excision (Hadfield’s Operation / Cone Excision)**:
    *   **Indication**: Discharge from **multiple** ducts, recurrent subareolar abscess, or major duct ectasia.
    *   **Procedure**: A circumareolar incision is made. The entire bundle of major ducts behind the nipple is dissected and excised as a cone of tissue.
    *   **Result**: The nipple is preserved, but breastfeeding is no longer possible from that breast. Nipple sensation may be reduced.

### Complications
*   **Mammary Duct Fistula**:
    *   If a subareolar abscess is incised and drained without removing the diseased duct, a fistula often forms between the skin (at the areolar margin) and the duct.
    *   **Treatment**: Excision of the fistula tract along with the infected duct (fistulectomy + total duct excision).
*   **Recurrent Abscess**: Common in smokers.

---
### Mnemonic for Discharge Colors
**"G-B-W"** (Great Big Worry? No, usually benign!)
*   **G**reen
*   **B**lack
*   **W**hite (Creamy)
*(Bloody discharge is less common in ectasia but mandates cancer exclusion)*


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
