---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 989
---

# Leiomyosarcoma - Smooth Muscle

# Leiomyosarcoma

## Definition and Overview
*   **Leiomyosarcoma** is a highly malignant and aggressive soft tissue neoplasm (sarcoma) that arises from **smooth muscle cells** or primitive mesenchymal cells differentiating along smooth muscle lines.
*   It typically arises **de novo** and does not result from the malignant transformation of a pre-existing benign [[leiomyoma]] (fibroid).
*   It accounts for a significant proportion of soft tissue sarcomas and can occur anywhere in the body where smooth muscle is present, but it has a predilection for certain sites.

## Common Sites of Involvement
1.  **[[Uterus]] (Myometrium):** This is the most common site. It usually presents in postmenopausal women (peak age: 4th to 6th decades of life).
2.  **Retroperitoneum and Abdominal Cavity:** Often grow to massive sizes before clinical detection.
3.  **Soft tissues of the Extremities:** Deep soft tissues of the thigh and leg.
4.  **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]]**
5.  **Walls of large blood vessels:** Particularly the inferior vena cava.

## Clinical Features
*   **Symptoms** vary depending on the primary anatomic site:
    *   **Uterine:** Rapid uterine enlargement, abnormal postmenopausal uterine bleeding, and pelvic pain or pressure.
    *   **Retroperitoneal/Intra-abdominal:** Palpable abdominal mass, vague abdominal discomfort, weight loss, and pressure symptoms on adjacent organs.
    *   **Extremities:** Firm, painless, and progressively enlarging mass in the deep tissues.

## Morphologic Features

> [!warning] Diagram Alert
> Gross and microscopic features of Leiomyosarcoma illustrating a fleshy, necrotic mass and histology showing interlacing fascicles of spindle cells with cigar-shaped nuclei and frequent mitoses

### Gross Pathology
*   Unlike benign leiomyomas which are firm, multiple, and well-circumscribed, a leiomyosarcoma typically presents as a **single, bulky, soft, and fleshy mass**.
*   It may form a polypoid mass projecting into a lumen (e.g., in the uterus) or diffusely infiltrate the surrounding tissue.
*   **Cut Section:** The cut surface is characteristically variegated, showing extensive areas of **[[haemorrhage]]**, **cystic degeneration**, and yellowish-grey **coagulative necrosis**. It lacks the classic whorled, firm, white appearance of a leiomyoma.

### Microscopic Pathology (Histopathology)
*   **Cellular Pattern:** The tumor is highly cellular and composed of malignant spindle-shaped **smooth muscle cells** characteristically arranged in **interlacing fascicles** or interwoven bundles.
*   **Cellular Morphology:** The individual cells have abundant, eosinophilic (pink-staining) cytoplasm and classic **cigar-shaped nuclei** (blunt-ended nuclei).
*   **Diagnostic Hallmarks of Malignancy:** The differentiation from a benign leiomyoma rests on three critical histopathologic criteria:
    1.  **Mitotic Activity:** The absolute hallmark of diagnosis and predictor of prognosis is the number of mitoses per high-power field (HPF). 
        *   *Criteria for malignancy:* Greater than **10 mitoses per 10 HPF** (with or without atypia), OR **5 to 10 mitoses per 10 HPF** accompanied by significant cellular atypia.
    2.  **Cellular Atypia:** The tumor exhibits marked pleomorphism, anisonucleosis, hyperchromatic nuclei, and frequently, bizarre multinucleated tumor giant cells.
    3.  **Tumour Necrosis:** The presence of coagulative tumor cell necrosis is a strong diagnostic indicator of malignancy.

## Immunohistochemistry (IHC) Markers
IHC is vital to confirm smooth muscle differentiation and to rule out other spindle cell neoplasms (like fibrosarcoma, malignant peripheral nerve sheath tumors, or gastrointestinal stromal tumors).
*   **Positive Markers:**
    *   **[[Clinical Aspects of Neoplasia|Vimentin]]**: General marker for tumors of mesenchymal origin.
    *   **Desmin**: Marker for myogenic (muscle) differentiation.
    *   **Smooth Muscle Actin (SMA)**: Specific for smooth muscle lineage.
    *   **h-Caldesmon**: Highly specific and sensitive marker for smooth muscle tumors.

## Spread and Prognosis
*   **Spread:** Like most sarcomas, leiomyosarcoma exhibits a strong propensity for **haematogenous metastasis**. The most frequent site for distant metastasis is the **[[Anantomical development of lungs|lungs]]**, followed by the liver, bone, and brain. Lymphatic spread to regional lymph nodes is rare.
*   **Prognosis:** The prognosis is generally poor and is highly dependent on tumor grade, size, depth, and stage at presentation. Retroperitoneal tumors have a particularly poor prognosis because they are often large and surgically inaccessible at the time of diagnosis.
*   **Recurrence:** There is a high rate of local recurrence following surgical excision. For uterine leiomyosarcoma, the 5-year survival rate is approximately 40%.

### Differentiating Leiomyoma vs. Leiomyosarcoma

| Feature | Leiomyoma (Benign) | Leiomyosarcoma (Malignant) |
| :--- | :--- | :--- |
| **Pathogenesis** | Arises from smooth muscle cells | Arises *de novo* from smooth muscle cells |
| **Gross Appearance** | Multiple, firm, well-circumscribed, characteristic whorled cut surface | Usually single, soft, fleshy, infiltrative borders |
| **Cut Surface** | White, solid | Prominent areas of **haemorrhage and necrosis** |
| **Microscopy** | Uniform spindle cells in interlacing fascicles | Pleomorphic spindle cells with severe atypia |
| **Mitoses** | Rare (<5 per 10 HPF) | **Frequent (>10 per 10 HPF**, or >5 with atypia) |
| **Necrosis** | Absent (may show hyaline or cystic change) | **Present (Coagulative tumor necrosis)** |
| **Metastasis** | None | Early haematogenous spread (especially to **lungs**) |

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
