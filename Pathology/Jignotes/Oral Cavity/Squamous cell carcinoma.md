---
status: pending
tags: []
subject: Pathology
topic: Oral Cavity
up: 553
---


# Squamous Cell Carcinoma of the Oral Cavity

Squamous cell carcinoma (SCC) of the oral cavity is the most common malignant neoplasm of the oral mucosa, comprising approximately 90% to 95% of all oral malignant tumours and about 5% of all human malignancies. 

### Epidemiology and Incidence
*   **Age:** Peak incidence in the Western world (UK/USA) is between 55 to 75 years of age. In developing nations like India, the peak incidence is earlier, typically between 40 to 45 years of age.
*   **Gender:** There is a definitive male preponderance.
*   **Geographic Variation:** It is highly prevalent in South Asian countries (India, Sri Lanka) largely due to endemic cultural habits such as chewing betel nut, chewing tobacco, and reversed smoking.

### Sites of Predilection
Although SCC can arise anywhere in the mouth, specific sites are much more prone to malignant transformation. In descending order of frequency, the common locations include:
1.  **Lower lip** (most common overall).
2.  **Tongue** (typically the lateral borders).
3.  **Anterior floor of the mouth**.
4.  **Buccal mucosa** (especially the alveolar lingual sulcus).
5.  **Palate**.

### Etiopathogenesis and Risk Factors
The development of oral squamous cell carcinoma is multifactorial, usually beginning as a precancerous lesion ([[leukoplakia]] or erythroplasia) that progressively undergoes epithelial dysplasia, carcinoma in situ, and eventually invasive carcinoma.

**Mnemonic to remember OSCC Risk Factors:** **"CATCH BAD"**
*   **C**hewing (Tobacco/Betel nut)
*   **A**lcohol
*   **T**eeth (Jagged/Sharp causing chronic trauma)
*   **C**hronic Submucous Fibrosis
*   **H**PV (Human Papillomavirus)
*   **B**ad hygiene (Poor orodental care)
*   **A**trophy of upper GI (Plummer-Vinson syndrome)
*   **D**ietary deficiencies (Vitamins A, C) / **D**enturues (ill-fitting)

| Association Level | Risk Factors & Etiological Agents |
| :--- | :--- |
| **Strong Association** | • **Tobacco:** Smoking and chewing (a primary driver of leukoplakia). <br> • **Alcohol:** Chronic consumption acts synergistically with tobacco. <br> • **Viral Infection:** [[Human papilloma virus]] (specifically high-risk types **HPV 16, 18, and 33**) is heavily implicated, particularly in the tonsillar crypts and base of tongue. |
| **Weak Association** | • **Chronic Irritation:** Continuous trauma from ill-fitting dentures or jagged teeth. <br> • **Dietary/Nutritional:** Deficiencies in Vitamin A, Vitamin C, and trace elements. <br> • **Oral Submucous Fibrosis:** Commonly seen in South Asian populations consuming excess chillies. <br> • **Pre-existing Syndromes:** Plummer-Vinson syndrome (characterized by upper alimentary tract atrophy). <br> • **Sunlight:** Ultraviolet radiation is a specific risk factor for cancer of the lower lip. <br> • **Poor hygiene:** Suboptimal orodental hygiene. |

### Molecular Alterations
At the molecular level, oral squamous cell carcinoma pathogenesis is driven by inherited or acquired genetic alterations. The most frequently identified mutations involve tumour suppressor genes and oncogenes, notably:
*   *p16*
*   *p53*
*   *Cyclin D*
*   *p63*
*   *PTEN*
*   *EGFR* (Epidermal Growth Factor Receptor).

> [!warning] Diagram Alert
> Flowchart showing the molecular and morphological progression from normal squamous mucosa -> hyperkeratosis/leukoplakia -> mild/moderate/severe dysplasia -> carcinoma in situ -> invasive squamous cell carcinoma, highlighting the accumulation of p53 and p16 mutations at different stages.

### Morphologic Features

#### Gross Pathology
Oral SCC can manifest on a background of leukoplakia (white patch) or erythroplasia (red, velvety patch). Grossly, it presents in four major macroscopic patterns:
1.  **Ulcerative Type:** The most frequent presentation. It forms an indurated, necrotic ulcer with characteristically firm, everted, or rolled edges.
2.  **Papillary / Fungating Type:** Presents as a soft, cauliflower-like, friable mass protruding into the oral cavity. 
3.  **Nodular Type:** Appears as a firm, slow-growing submucosal nodule.
4.  **Scirrhous Type:** Characterized by deep, hard infiltration into the underlying connective tissues and muscle.

#### Microscopic Pathology
Histologically, tumours range from well-differentiated keratinizing neoplasms to highly undifferentiated (anaplastic) carcinomas. 
*   **Well-Differentiated SCC:** Shows prominent structural resemblance to normal squamous epithelium. Defining features include the presence of prickle cells, distinct intercellular bridges (desmosomes), and characteristic keratin pearls (horn pearls) formed by concentric layers of squamous cells with central laminated keratin.
*   **Poorly Differentiated SCC:** Characterized by marked cellular pleomorphism, nuclear hyperchromatism, frequent and atypical mitotic figures, absent intercellular bridges, and little to no keratinization.
*   **Surrounding Tissue:** The adjacent, non-infiltrating epithelium frequently displays varying degrees of epithelial dysplasia or carcinoma in situ.

#### Important Histological Variants
*   **[[Verrucous Carcinoma]]:** A specialized, exophytic, and slow-growing variant. It is extremely well-differentiated with minimal cytologic atypia. It has a very good prognosis because it is locally destructive but rarely metastasizes.
*   **Spindle Cell Carcinoma (Sarcomatoid SCC):** An uncommon, highly aggressive variant featuring spindle-shaped tumour cells that mimic a sarcoma.

### Spread and Prognosis
The biologic behaviour and prognosis of the tumour heavily depend on its anatomical location, histological grade, and stage at diagnosis.

*   **Direct Spread:** Infiltrates locally into underlying submucosa, muscle, and occasionally adjacent bone (mandible/maxilla).
*   **Lymphatic Metastasis:** Early and frequent spread occurs to the regional cervical lymph nodes. Metastasis is notably rapid in carcinomas of the tongue and soft palate. 
*   **Haematogenous Metastasis:** Occurs in later stages (or in poorly differentiated tumours), spreading distally to the mediastinal lymph nodes, lungs, liver, and bones.

*Prognostic comparison:* 
*   **Lip Carcinoma:** Generally carries a favourable prognosis due to its highly visible location (allowing early detection) and a relatively lower and later tendency to metastasize to regional lymph nodes.
*   **Intraoral Carcinoma:** Often carries a much poorer prognosis as it remains asymptomatic in early stages, leading to late clinical detection and early metastasis to the cervical lymph nodes.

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
