---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 990
---


# Synovial Sarcoma (Malignant Synovioma)

### Definition and Histogenesis
Synovial sarcoma, also known as malignant synovioma, is a highly distinctive and aggressive soft tissue sarcoma. 
*   Despite its name, it does **not** arise from true synovial cells. 
*   It is believed to originate from multipotent mesenchymal cells that have the capacity to differentiate along multiple cell lines. This explains why the tumour can occur in regions completely devoid of normal synovial tissue.

### Clinical Features and Locations
*   **Age:** It predominantly affects young adults, typically presenting in individuals under 40 years of age.
*   **Presentation:** It characteristically presents as a slow-growing but distinctly painful mass.
*   **Common Sites:** The most frequent locations are the extremities, with a strong predilection for the lower extremity. 
*   **Anatomic Distribution:** The lesions typically arise close to large joints, tendon sheaths, bursae, and the joint capsule. 
    *   *Exam Catch:* It almost **never** arises within the joint cavities themselves.
*   **Unusual Sites:** Because it originates from multipotent cells rather than mature synovium, it can also develop in the anterior abdominal wall, parapharyngeal region, and pelvis.

### Spread and Metastasis
Unlike most carcinomas that prefer lymphatic spread, synovial sarcoma behaves like a typical sarcoma and undergoes haematogenous spread (via the blood stream).
*   The most common site for metastatic deposits is the [[Anantomical development of lungs|lungs]].

---

### Morphology

#### Gross Appearance
*   The tumour size is highly variable. 
*   It is generally a grey-white, round to multilobulated mass that appears well-circumscribed and encapsulated.
*   **Cut Section:** Exhibits a characteristic fishflesh-like sarcomatous appearance. 
*   Advanced lesions frequently demonstrate foci of calcification, cystic spaces, and areas of [[haemorrhage]] and ischaemic necrosis.

#### Microscopic Features
> [!warning] Diagram Alert
> microscopic appearance of synovial sarcoma showing the characteristic biphasic cellular pattern with gland-like epithelial structures surrounded by interlacing spindle cells

The classic hallmark of synovial sarcoma is a biphasic cellular pattern, consisting of two morphologically distinct cell types growing together:

| Feature | Epithelial-like cells | Spindle cells |
| :--- | :--- | :--- |
| **Cell Shape** | Cuboidal to columnar cells | Plump to oval spindle-shaped cells |
| **Arrangement** | Form clefts, nests, or gland-like structures | Form interlacing bands and fascicles (resembling fibrosarcoma) |
| **Reticulin fibres** | Absent within the epithelial foci | Present and surround the individual spindle cells |

*   **Stroma:** The intervening stroma often contains a myxoid matrix, prominent calcification, and areas of hyalinisation. 
*   **Atypia:** Surprisingly, mitoses and multinucleate giant cells are infrequent, belying the highly malignant nature of the tumour.

---

### Immunohistochemistry (IHC)
Confirming the diagnosis of the classic biphasic type requires specific marker positivity:
*   **Cytokeratin (CK):** Both the epithelial-like cells and the spindle cells are classically positive for this epithelial marker.
*   **Epithelial Membrane Antigen (EMA):** Frequently positive.
*   **[[Clinical Aspects of Neoplasia|Vimentin]]:** Positive in the spindle cell component.

---

### Exam Mnemonic: **S.Y.N.O.V.I.A.L.**
To easily recall the most highly tested points about Synovial Sarcoma:
*   **S**pindle and epithelial cells (**biphasic cellular pattern**)
*   **Y**oung adults (< 40 years)
*   **N**ear joints (but *never* inside the joint cavity)
*   **O**ften positive for **Cytokeratin** (both cell types)
*   **V**ia blood (haematogenous route) 
*   **I**ntense pain (presents as a **painful mass**)
*   **A**ll over (can occur in aberrant locations like the abdominal wall or parapharyngeal region)
*   **L**ungs are the most common site of metastasis / **L**ower extremity is the most common primary site.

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
