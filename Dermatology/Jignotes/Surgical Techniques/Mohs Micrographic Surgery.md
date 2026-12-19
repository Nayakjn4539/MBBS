---
status: pending
tags: []
subject: Dermatology
topic: Surgical Techniques
up: 322
---

# Mohs Micrographic Surgery

### Fundamentals and History of Mohs Micrographic Surgery

Mohs micrographic surgery is an advanced, tissue-sparing surgical technique utilized primarily for the treatment of cutaneous malignancies. It was originally developed by Frederic Mohs at the University of Wisconsin in the 1930s. The original procedure utilized zinc chloride paste to fix the tissue *in vivo* before surgical excision. In the 1970s, the procedure was modernized by Dr. Tromovitch and Dr. Stegman in San Francisco, evolving into the fresh frozen tissue variant that is the standard of care today.

The hallmark of the technique is the evaluation of 100% of the surgical margin through the use of horizontal sections (in contrast to the vertical "bread-loaf" sectioning used in standard surgical pathology). This exhaustive margin control, combined with precise spatial mapping, allows for the highest possible cure rates while maximally sparing normal adjacent tissue, which optimizes cosmetic outcomes and prevents functional defects in sensitive anatomic locations.

> [!warning] Diagram Alert
> flowchart showing the stepwise process of tissue excision, mapping, horizontal sectioning, and microscopic examination in mohs micrographic surgery

### Surgical Technique and Pathology Principles

1.  **Excision:** The tumor is excised with a narrow clinical margin.
2.  **Mapping and Orientation:** The excised tissue is color-coded with specific dyes and mapped carefully to correspond exactly with the surgical defect on the patient.
3.  **Horizontal Sectioning:** The tissue is flattened and sectioned horizontally in a cryostat, ensuring the entire deep and peripheral margin is mounted on a single slide.
4.  **Microscopic Evaluation:** The surgeon doubles as the pathologist, examining the frozen sections to detect any residual tumor nests.
5.  **Targeted Re-excision:** If a positive margin is found, its exact anatomical location is pinpointed on the map, and an additional layer of tissue is taken *only* from the involved area. This cycle repeats until all margins are negative.

**Staining Modalities:**
*   **Standard H&E:** Often used as the baseline stain.
*   Toluidine blue: A metachromatic stain that highlights the loose, fibromyxoid stroma of [[basal cell carcinoma]], highly useful for rapid identification during the procedure.
*   Immunohistochemical stains: Leveraged for tumors that are difficult to visualize on standard frozen sections. 

### Clinical Indications

Joint task forces have established strict appropriate-use criteria to prevent the overuse of Mohs micrographic surgery in inappropriate clinical settings. 

**Mnemonic for Indications: CARING**
*   **C**osmetic and functionally important areas (e.g., genital, perianal, hand, foot, nail units).
*   **A**ggressive histologic subtypes (e.g., infiltrative, morpheaform, micronodular, perivascular, or perineural).
*   **R**ecurrent or incompletely excised nonmelanoma skin cancer.
*   **I**mmunosuppressed patients or tumors in previously Irradiated skin/scars.
*   **N**ew large tumors (>1.0 cm on face; >2.0 cm on trunk/extremities) or tumors with poorly defined clinical margins.
*   **G**enetic conditions carrying a high risk of neoplasms (e.g., basal cell nevus syndrome, [[xeroderma pigmentosum]]).

> [!warning] Diagram Alert
> illustration of the h-zone of the face demonstrating the areas of highest risk for tumor recurrence where mohs surgery is strongly indicated

| Anatomic Location/Characteristics | Size Threshold for Mohs Surgery |
| :--- | :--- |
| **High-Risk (H-zone)**: Eyes, ears, nose, lips | > 0.4 cm |
| **Medium-Risk**: Rest of the face, scalp, neck | > 1.0 cm |
| **Low-Risk**: Trunk and extremities | > 2.0 cm |

### Efficacy and Cure Rates

The exhaustive margin evaluation yields the highest cure rates among all treatment modalities for cutaneous neoplasms.

*   **Primary basal cell carcinoma**: 99% cure rate.
*   **Recurrent basal cell carcinoma**: 95% cure rate.
*   **Primary squamous cell carcinoma (Skin and Lip)**: 5-year recurrence rate of 3.1% (compared to 10.9% for standard modalities).
*   **Squamous cell carcinoma of the ear**: 5-year recurrence rate of 5.3% (compared to 18.7% for standard modalities).
*   **Locally recurrent squamous cell carcinoma**: 10% recurrence rate (compared to 23.3% for standard modalities).

### Applications in Specific Tumors

While basal cell carcinoma and [[squamous cell carcinoma]] are the most common indications, the technique is highly effective for a wide variety of rarer, aggressive, or recurrent skin tumors:

#### Dermatofibrosarcoma Protuberans (DFSP)
*   Standard wide local excision yields a recurrence rate between 11% and 50% due to asymmetric, deep subclinical extensions.
*   Mohs micrographic surgery dramatically reduces the recurrence rate of [[dermatofibrosarcoma protuberans]] to approximately 2%.

#### Microcystic Adnexal Carcinoma (MAC)
*   These tumors typically display extensive perineural invasion that travels far beyond the visible clinical margin. Mohs surgery is the undisputed treatment of choice to track these deep, subtle extensions.

#### Merkel Cell Carcinoma (MCC)
*   Utilizing Mohs surgery reduces the local recurrence rate of [[Merkel cell carcinoma]] from 16% to near 0%. 
*   *Note:* It is frequently combined with adjuvant radiation therapy to the primary site and draining lymph node basins for optimal local-regional control.

#### Melanoma (Malignant Melanoma)
*   The use of Mohs surgery for melanoma in situ and invasive [[melanoma]] remains debated. 
*   Traditional H&E stained frozen sections can make identifying atypical melanocytes difficult due to freezing artifacts. 
*   When used, it is increasingly paired with rapid immunostains (such as MelanA, MITF, or SOX-10) to accurately interpret margins. Alternatively, staged excision with permanent sections (the "Slow Mohs" technique) is widely utilized to achieve tissue sparing with the reliability of permanent pathology.

#### Other Applicable Neoplasms
*   Atypical fibroxanthoma
*   Mucinous carcinoma (lowers recurrence from 34% to 13%)
*   [[Extramammary Paget's disease]]
*   Sebaceous carcinoma
*   Squamous cell carcinoma of the nail bed and Bowen's disease of the digit (tissue sparing may prevent the need for digital amputation).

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
