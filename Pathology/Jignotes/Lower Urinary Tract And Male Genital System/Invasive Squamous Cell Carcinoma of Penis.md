---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 754
---

# Invasive Squamous Cell Carcinoma of Penis

### Epidemiology and Incidence
*   **Geographic Variation:** Represents less than 1% of all male cancers in Western countries (e.g., the United States); however, the incidence is significantly higher (up to 10% of all male cancers) in parts of Asia, Africa, and Latin America. 
*   **Race:** Occurs 3 to 4 times more commonly in black males than in white males.
*   **Age:** Predominantly affects males over 50 years of age, with the greatest incidence occurring between 45 and 60 years.
*   **Cultural Factors:** The cancer is exceptionally rare among Jewish and Muslim populations, directly correlated to the religious and cultural practice of early circumcision. 

### Aetiopathogenesis and Risk Factors
The pathogenesis of invasive squamous cell carcinoma of the penis is strongly linked to chronic irritation and viral oncogenesis:
*   **[[Human Papilloma Virus]] (HPV):** There is a well-established causal association with high-risk HPV types, specifically HPV 16 and HPV 18. Viral DNA is frequently integrated into the nuclei of the malignant cells.
*   **Lack of Circumcision:** The uncircumcised state predisposes the individual to the local accumulation of desquamated epithelial cells and secretions.
*   **Smegma Accumulation:** Poor genital hygiene leads to the retention of smegma beneath the foreskin. This acts as a chronic local irritant and is believed to be highly carcinogenic.

> **Mnemonic for Risk Factors: HUMP**
> *   **H** - Human Papilloma Virus (HPV 16, HPV 18)
> *   **U** - Uncircumcised status
> *   **M** - Men over 50 years of age
> *   **P** - Poor hygiene leading to smegma accumulation

### Precursor Lesions (Carcinoma In Situ)
Invasive carcinoma is often preceded by strictly intraepithelial neoplastic changes, collectively known as [[Penile Intraepithelial Neoplasia]] (PeIN). Important clinical variants include:
*   **Bowen disease:** Presents as well-marginated, reddish plaques or [[leukoplakia]] on the shaft of the penis.
*   **Erythroplasia of Queyrat:** Presents as reddish, velvety patches specifically located on the glans penis or foreskin; most common in uncircumcised men.

### Morphologic Features
#### Gross Pathology
*   **Locations:** The tumour arises, in decreasing order of frequency, on the fraenum, the prepuce (foreskin), the glans penis, and the coronal sulcus.
*   **Growth Patterns:** The lesion typically manifests in one of two macroscopic forms:
    1.  **Exophytic pattern:** Appears as a papillary tumour or cauliflower-like, friable warty mass protruding outward.
    2.  **Ulcerative pattern:** Presents as a flat, indurated, endophytic lesion with rolled or everted edges, prone to central ulceration and necrosis.

> [!warning] Diagram Alert
> Schematic drawing and gross specimen photograph comparing the exophytic cauliflower-like pattern and the flat ulcerative pattern of squamous cell carcinoma on the glans penis and coronal sulcus

#### Microscopic Pathology
*   **Differentiation:** Most cases show a well-differentiated squamous cell carcinoma to moderately-differentiated morphology, identical to squamous cell carcinomas at other body sites.
*   **Cellular Features:** Sections reveal infiltrating nests, whorls, and cords of malignant squamous cells.
*   **Key Histological Hallmarks:** Characterised by the formation of concentric **keratin pearls** and the presence of prominent **intercellular bridges** (desmosomes). 

### Spread and Metastasis
*   **Lymphatic Spread:** The primary and early route of dissemination is via lymphatic vessels to the regional lymph nodes, specifically the superficial and deep inguinal nodes.
*   **Haematogenous Spread:** Visceral metastasis through the bloodstream (e.g., to lungs, liver, or bone) is a late manifestation and remains uncommon, occurring only in highly advanced cases.

### Clinicopathological Summary

| Feature | Description |
| :--- | :--- |
| **Tumour Origin** | Malignant proliferation of squamous cells of penile skin |
| **Peak Age Group** | 45 to 60 years |
| **Common Locations** | Fraenum, prepuce, glans penis, coronal sulcus |
| **Viral Association** | High-risk HPV 16 and HPV 18 |
| **Primary Route of Spread** | Lymphatic dissemination to regional lymph nodes |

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
