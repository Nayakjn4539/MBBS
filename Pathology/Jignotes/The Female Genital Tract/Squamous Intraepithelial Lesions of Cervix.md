---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 798
---

# Squamous Intraepithelial Lesions of Cervix

Squamous Intraepithelial Lesions (SIL) or [[Cervical Intraepithelial Neoplasia]] (CIN) are precancerous, non-invasive epithelial abnormalities of the uterine cervix that precede the development of invasive [[Squamous cell carcinoma]]. These lesions predominantly originate at the transformation zone (squamocolumnar junction) of the cervix.

#### Aetiopathogenesis
The development of SIL is strongly and directly linked to sexually transmitted infection with [[Human Papilloma Virus|Human papillomavirus]] (HPV). 

*   **Low-risk HPV types (HPV 6, 11):** These strains do not integrate into the host genome. They are primarily associated with mild dysplasia (L-SIL) and benign genital warts known as [[condyloma acuminatum]].
*   **High-risk HPV types (HPV 16, 18, 31, 33):** These strains integrate their viral DNA into the host cell nucleus. They are heavily implicated in severe dysplasia (H-SIL) and invasive cervical cancer.

**Molecular Mechanism of High-Risk HPV:**
Upon integration, high-risk HPV overexpresses two major viral oncoproteins, E6 and E7, which hijack normal cell cycle regulators.
*   **E6 oncoprotein:** Binds to and inactivates the tumor suppressor gene p53, thereby preventing normal apoptosis of damaged cells.
*   **E7 oncoprotein:** Binds to and inactivates the RB-1 (retinoblastoma) tumor suppressor gene. This releases the E2F transcription factor, leading to uncontrolled cellular proliferation.

> **Mnemonic to remember viral oncoproteins:** 
> * **"7-Up Root Beer"**: E**7** inhibits **Rb** (Root Beer).
> * **"6 targets 53"**: E**6** inhibits p**53**.

*   **Cofactors:** Progression to malignancy is influenced by additional risk factors such as cigarette smoking, immunodeficiency (e.g., HIV infection), and multiparity.

#### Classification Systems
The grading of these lesions evaluates the thickness of epithelial involvement. Historically classified via the CIN system, it is now routinely reported using The Bethesda System (TBS) for cytopathology.

| The Bethesda System (TBS) | CIN Equivalent | Dysplasia Grade | Extent of Epithelial Involvement | Associated HPV Types |
| :--- | :--- | :--- | :--- | :--- |
| **L-SIL** (Low-grade SIL) | CIN I | Mild | Lower 1/3rd | 6, 11 |
| **H-SIL** (High-grade SIL) | CIN II | Moderate | Lower 2/3rds | 16, 18 |
| **H-SIL** (High-grade SIL) | CIN III | Severe / Carcinoma in situ | > 2/3rds to full thickness | 16, 18 |

#### Morphological and Histological Features
> [!warning] Diagram Alert
> Histological progression of normal cervical epithelium to CIN I, CIN II, CIN III, and Carcinoma in situ

**1. L-SIL (CIN I):**
*   Dysplastic squamous cells are confined to the **lower one-third** of the epithelium.
*   The upper epithelial layers exhibit prominent viral cytopathic effects known as Koilocytic atypia. 
*   Koilocytes are characteristic cells showing hyperchromatic, wrinkled nuclei surrounded by a crisp, clear perinuclear halo and peripheral cytoplasmic condensation.

**2. H-SIL (CIN II):**
*   Atypical, dysplastic cells extend into the **middle third** (up to two-thirds) of the epithelial thickness.
*   Loss of normal basal polarity and presence of mitotic figures above the basal layer.
*   The upper layers still show differentiation, and Koilocytes may be present but are less prominent.

**3. H-SIL (CIN III / Carcinoma In Situ):**
*   Dysplastic cells encompass **more than two-thirds** to the **entire thickness** of the epithelium.
*   Complete loss of cellular maturation and stratification.
*   Abundant atypical mitoses, marked pleomorphism, and hyperchromasia.
*   **Crucial defining feature:** The basement membrane is strictly intact, with absolutely no stromal invasion.

#### Screening and Cytological Diagnosis
The Papanicolaou smear (Pap smear) is the gold standard exfoliative cytology test used globally for the early detection of precancerous cervical lesions. Samples are typically obtained using an Ayre's spatula directly from the transformation zone. 

**Cytological Criteria of Malignancy on Pap Smear:**
*   Increased nucleus-cytoplasmic (N:C) ratio.
*   Nuclear pleomorphism and anisonucleosis (variation in size/shape).
*   Hyperchromatic nuclei with coarse, irregular, and angulated chromatin clumping.
*   Presence of characteristic Koilocytes marking HPV infection.

#### Clinical Course, Progression, and Management
*   **Progression:** Not all dysplastic lesions inevitably turn into cancer. Most low-grade lesions (L-SIL) regress spontaneously due to immune clearance of HPV. However, high-grade lesions (H-SIL) carry a significantly higher risk of progressing to invasive Squamous cell carcinoma if untreated.
*   **Diagnosis Confirmation:** Any abnormal Pap smear must be followed up by colposcopy and directed biopsy. During colposcopy, the application of acetic acid causes the abnormal dysplastic areas to turn distinctively white, guiding the biopsy site.
*   **Management:** While L-SIL is typically managed with watchful waiting and repeated Pap smears, H-SIL demands surgical excision or ablation (e.g., conization).
*   **Prevention:** The administration of a prophylactic [[HPV vaccine]] (targeting strains 6, 11, 16, and 18) prior to sexual debut has proven highly effective in preventing both infection and subsequent SIL development.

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
