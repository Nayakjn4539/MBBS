---
status: pending
tags: []
subject: Gynaecology
topic: Palliative Care For Gynaecological Cancers
up: 318
---

# Interstitial radiotherapy

### Interstitial Radiotherapy in Gynaecological Palliative Care

**Definition**
Interstitial radiotherapy is a specialized form of **brachytherapy** where radioactive sources are inserted directly into the tumor tissue or the tumor bed using rigid needles, flexible tubes, or catheters. Unlike intracavitary brachytherapy (which places sources in natural body cavities like the uterus or vagina), interstitial techniques allow radiation delivery to tumors that are anatomically irregular or have extended beyond the reach of standard applicators.

**Role in Palliative and Recurrent Care**
In the context of gynecological malignancies, particularly [[Carcinoma of Cervix|cervical cancer]] and [[vaginal cancer]], interstitial radiotherapy is often utilized when the disease is advanced, recurrent, or anatomically distorted, making curative surgery or standard intracavitary radiation impossible.

**Indications**
*   **Recurrent Cervical Cancer:** Specifically for patients with regional recurrence after surgery or those with extensive parametrial involvement who require a boost dose.
*   **Advanced Vaginal Cancer:** Used for primary invasive carcinoma of the vagina or recurrences in the vaginal vault where the tumor thickness exceeds 0.5 cm, making intracavitary application insufficient.
*   **Symptom Control (Palliative):**
    *   Control of intractable **vaginal bleeding** (Hemostasis).
    *   Reduction of offensive **vaginal discharge** due to necrotic tumor.
    *   Relief of **pelvic pain** caused by tumor bulk pressing on nerves.
*   **Distorted Anatomy:** When the cervical os cannot be located or the vaginal fornices are obliterated (e.g., post-hysterectomy recurrence), preventing the placement of standard tandem and ovoids.

**Technique and Equipment**
The procedure is invasive and typically requires regional (spinal/epidural) or general anesthesia.

1.  **Template Application:** A perineal template (e.g., the **Syed-Neblett template**) is commonly used to guide the needles. This template ensures uniform spacing and parallel placement of the needles to optimize dose distribution.
2.  **Needle Insertion:** Hollow steel needles or plastic catheters are inserted through the perineum directly into the tumor mass and parametria.
3.  **Imaging:** Positioning is confirmed using fluoroscopy, [[Computed Tomographyscan|CT scan]], or [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] to ensure coverage of the tumor volume and avoidance of organs at risk (bladder, rectum).
4.  **Loading:** The radioactive source (commonly **Iridium-192**) is loaded into the needles/catheters, usually via a remote afterloading system to protect healthcare staff from radiation exposure.

> [!warning] Diagram Alert
> Illustration of the Syed-Neblett perineal template with interstitial needles inserted into a vaginal/cervical tumor mass relative to the bladder and rectum

**Radioisotopes Used**
*   **Iridium-192 (192Ir):** The most common isotope used for interstitial implants due to its high specific activity and manageable half-life.
*   **Cesium-137 (137Cs):** Historically used but less common now for interstitial application.
*   **Iodine-125 (125I):** Sometimes used for permanent implants.

**Dosimetry and Planning**
*   **High-Dose Rate (HDR):** Delivers high intensity radiation over a short period (minutes). Often requires multiple fractions.
*   **Low-Dose Rate (LDR):** Delivers continuous radiation over several days. The patient must remain hospitalized and immobilized.
*   **Goal:** To deliver a tumoricidal dose (or palliative dose) to the target volume while sparing critical structures like the **[[bladder]]**, **rectum**, and **sigmoid colon**.

**Advantages in Palliative Care**
*   **Direct Delivery:** Delivers a very high dose of radiation to the core of the tumor.
*   **Rapid Fall-off:** The radiation dose drops off rapidly outside the tumor, theoretically sparing surrounding normal tissues better than external beam radiation (EBRT).
*   **Anatomical Flexibility:** Can treat irregular tumor shapes that do not fit standard applicators.

**Complications**
Because this is an invasive procedure often performed on previously irradiated or compromised tissue, complications can be significant.

| Complication Type | Specific Complications |
| :--- | :--- |
| **Acute (Immediate)** | â€¢ Hemorrhage from needle insertion sites<br>â€¢ Uterine/Vaginal **perforation**<br>â€¢ Infection/Sepsis<br>â€¢ Anesthetic complications |
| **Late (Chronic)** | â€¢ **Vesicovaginal fistula** or **[[Rectovaginal fistula]]** (due to tissue necrosis)<br>â€¢ Vaginal stenosis/shortening<br>â€¢ Soft tissue **[[Tissue Necrosis\|necrosis]]**<br>â€¢ Ureteral stricture |

**Prognosis in Recurrent/Palliative Settings**
*   **Recurrent Cervical Cancer:** A 25% survival rate can be expected in patients treated with radiation (often including interstitial techniques) for a postsurgical recurrence.
*   **Symptom Relief:** High success rate in controlling bleeding and discharge, though long-term survival depends on distant metastasis status.

**Mnemonic for Complications of Interstitial Brachytherapy: PINS**
*   **P** - **P**erforation (Bladder/Rectum) / **P**ain
*   **I** - **I**nfection
*   **N** - **N**ecrosis (Tissue/Vaginal) / **N**odes (treatment of nodal recurrence)
*   **S** - **S**tenosis / **S**tricture (Ureteral)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
