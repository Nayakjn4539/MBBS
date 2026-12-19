---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 917
---

# Squamous Cell Carcinoma of Skin

### Definition
[[Squamous Cell Carcinoma]] (SCC) of the skin is a malignant proliferation of squamous cells that is characteristically recognized by the formation of keratin pearls. It typically arises in the sun-exposed areas of older individuals.

### Aetiology and Risk Factors
The pathogenesis of Squamous Cell Carcinoma is strongly linked to both genetic and environmental factors:
*   **Ultraviolet Radiation:** Risk factors stem predominantly from UVB-induced DNA damage secondary to prolonged exposure to sunlight. 
*   **Genetic Disorders:** Patients with [[albinism]] and [[xeroderma pigmentosum]] are at a markedly increased risk due to impaired protection or DNA repair mechanisms.
*   **Immunosuppression:** Conditions such as [[HIV  AIDS|HIV infection]] or the use of [[immunosuppressive therapy]] increase susceptibility.
*   **Chemical Exposure:** Exposure to [[arsenic]], as well as industrial carcinogens like coal tars and oils, are notable risk factors.
*   **Chronic Inflammation:** Lesions can develop in areas of chronic tissue damage, including chronic ulcers, tracts from draining osteomyelitis, and old burn scars. 
*   **Eponym:** Malignancies that specifically arise within old burn scars are termed Marjolin's ulcers.

*Mnemonic for Risk Factors of SCC:* **SCARS**
*   **S**unlight (UVB) / Solar keratosis
*   **C**hemicals (Coal tar, oils)
*   **A**rsenic / Albinism
*   **R**adiation / Rx immunosuppression
*   **S**cars (Burns, chronic ulcers)

### Precursor Lesions
*   **[[Actinic keratosis]]**: Also known as solar keratosis, this is a well-recognized precursor lesion. It classically presents as a hyperkeratotic, scaly plaque on sun-exposed regions such as the face, back, or neck.

### Clinical Features and Gross Morphology
*   SCC frequently presents as crusted or scaly patches on the skin featuring a red, inflamed base, or as a persistent, nonhealing ulcer.
*   It typically appears as a growing nodular mass or a raised fungating, polypoid verrucous lesion.
*   When presenting as an ulcerated growth, it classically features elevated and indurated margins.
*   On the face, the lesion classically involves the lower lip.

### Microscopic Features
The diagnosis of Squamous Cell Carcinoma requires the identification of invasive features and cellular atypia:
*   There is an irregular downward proliferation of epidermal cells into the underlying dermis.
*   The malignant cells demonstrate significant atypia, characterized by variation in cell size and shape, nuclear hyperchromatism, and the presence of atypical mitotic figures.
*   Well-differentiated tumors maintain recognizable intercellular bridges and exhibit individual cell keratinization.
*   The cells often arrange themselves in a whorled pattern, creating horn pearls (or keratin pearls) that contain a central core of laminated keratin material.
*   Poorly differentiated or anaplastic forms lack these keratin pearls and are composed of highly atypical cells.

> [!warning] Diagram Alert
> microscopic illustration showing irregular downward proliferation of epidermal cells with horn pearls and intercellular bridges

### Grading (Broders' Grading System)
The histological grading of SCC is based on the percentage of anaplastic cells present within the tumor, combined with the degree of atypicality, presence of keratinization, and depth of penetration.

| Grade | Percentage of Anaplastic Cells | Description |
| :--- | :--- | :--- |
| **Grade I** | Less than 25% | Well-differentiated |
| **Grade II** | 25% to 50% | Moderately-differentiated |
| **Grade III** | 50% to 75% | Poorly-differentiated |
| **Grade IV** | More than 75% | Anaplastic / Undifferentiated |

### Variants
*   **[[Keratoacanthoma]]**: A distinct, well-differentiated variant of Squamous Cell Carcinoma that develops rapidly and can regress spontaneously. It classically presents as a cup-shaped tumor filled with keratin debris.
*   **Spindle cell carcinoma**: An uncommon variant consisting predominantly of spindle-shaped tumor cells.
*   **Adenoid squamous cell carcinoma**: A variant displaying adenoid (gland-like) changes within a portion of the tumor.

### Prognosis and Treatment
*   The primary modality of treatment is surgical excision. 
*   Despite its malignant nature, metastasis from primary cutaneous Squamous Cell Carcinoma is generally uncommon.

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
