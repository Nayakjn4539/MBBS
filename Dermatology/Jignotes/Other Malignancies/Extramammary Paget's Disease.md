---
status: pending
tags: []
subject: Dermatology
topic: Other Malignancies
up: 290
---

# Extramammary Paget's Disease

### Extramammary Paget's Disease (EMPD)

Extramammary Paget's disease (EMPD) is a rare, malignant intraepidermal neoplasm that arises in apocrine-gland-bearing skin. The most common locations for EMPD are the anogenital region and axillary region. The clinical appearance of all types of EMPD is identical, but its association with an underlying carcinoma varies significantly by anatomic location.

#### Clinical Features
*   **Initial Presentation:** Often begins as a nonhealing, banal eczematous patch that persists despite conventional treatments.
*   **Symptoms:** Intense pruritus is highly common and a classic feature.
*   **Advanced Disease Signs:** Nodularity, induration, and bleeding represent late signs of progression.
*   **Pigmentation:** The lesions can present as either hyperpigmented or hypopigmented plaques.
*   **"Underpants Erythema":** Erythema spanning the entire genital area is a specific, poor prognostic sign that indicates widespread lymphatic involvement within the pelvic basin.

> [!warning] Diagram Alert
> clinical photograph showing a sharply demarcated, erythematous, eczematous-appearing plaque in the groin or perianal area typical of extramammary paget's disease

#### Pathogenesis and Classification
The majority of EMPD cases originate as an intraepidermal neoplasm without an underlying carcinoma (and may subsequently become invasive). Overall, an underlying malignancy is found in approximately 35% of EMPD patients.

EMPD is broadly divided into four distinct forms:
1. Primary EMPD (arising intraepidermally), presenting with or without invasion.
2. EMPD associated with an underlying apocrine carcinoma.
3. EMPD associated with an underlying adjacent malignancy.
4. EMPD associated with an underlying distant carcinoma.

**Cancer Associations Based on Anatomic Site**
| Anatomic Site | Risk of Associated Adnexal Neoplasm | Risk of Distant Carcinoma & Organ Sites |
| :--- | :--- | :--- |
| **Vulvar EMPD** | 4–17% | 11–20% (breast, cervix, [[vagina]], [[bladder]], colon, rectum, ovary, liver, gallbladder, skin). |
| **Perianal EMPD** | 7–10% | 15–45% (rectum, stomach, breast, [[ureter]]). |
| **Penoscrotal EMPD** | - | 11% (prostate, bladder, testicles, ureter, [[kidney]]). |

*Mnemonic for EMPD cancer tracking:* **"P-A-G-E-T-S"** 
**P**elvic/Prostate (Penoscrotal), **A**norectal (Perianal), **G**U/GI tract, **E**xamine internally, **T**esticles, **S**ystemic spread.

#### Histopathology and Immunohistochemistry
Histologically, EMPD must be distinguished from pagetoid Bowen's disease and [[melanoma]]. Unlike Bowen's disease, EMPD completely lacks dyskeratosis, and the intervening, nonvacuolated epidermal cells are generally not atypical. 

*   **Special Stains:** Stains for mucin and carcinoembryonic antigen (CEA) are positive in EMPD, while they are negative in pagetoid Bowen's disease.
*   **RCAS1:** This marker is highly sensitive for EMPD cells, and measuring serum levels of this marker can be used to track patients with invasive disease.

> [!warning] Diagram Alert
> histology slide highlighting large, round, pale-staining paget cells lacking intercellular bridges, spreading singly and in small nests through the epidermis

**Immunophenotyping for EMPD Origin**
Immunohistochemical stains define whether the disease is a primary cutaneous condition or represents secondary spread from a distant malignancy. Primary cutaneous EMPD has an immunophenotype identical to apocrine epithelium.

| Staining Pattern / Origin | Immunophenotype Features | Diagnostic Implication |
| :--- | :--- | :--- |
| **Type I (Endodermal pattern)** | CK7 positive, CK20 positive, GCDFP15 negative | Associated with secondary EMPD and distant cancers. |
| **Type II (Ectodermal pattern)** | CK7 positive, CK20 negative, GCDFP15 positive | Cutaneous origin (Primary EMPD). |
| **Urothelial Spread** | Uroplakin positive, p63 positive | Spread from underlying bladder carcinoma or urothelial carcinoma. |
| **Anorectal Spread** | CK7 negative, CDX2 positive, CK20 positive | Spread from underlying rectal carcinoma. |
| **Prostatic Spread** | PSA positive or P504S positive | Spread from [[prostatic adenocarcinoma]]. |

*Note:* A positive p63 stain in vulvar EMPD strongly suggests an underlying urothelial carcinoma. Conversely, PSA positivity can actually occur in female patients with EMPD, and not all males with PSA-positive EMPD cells necessarily have underlying prostate cancer.

#### Differential Diagnosis
Given its clinical presentation, EMPD is frequently misdiagnosed early on as:
*   Chronic eczema.
*   [[Acute Eczematous Dermatitis|Contact dermatitis]].
*   [[Lichen sclerosus]].
*   [[Intertrigo]].
*   Pagetoid Bowen's disease.

#### Workup and Management
*   **Comprehensive Cancer Workup:** An extensive, targeted cancer workup based on the histologic staining pattern and anatomic location is critical. Prolonged follow-up and internal malignancy screening are required because patients maintain an increased risk of secondary cancers for years following their initial EMPD diagnosis.
*   **Surgical Excision:** [[Mohs micrographic surgery]] is heavily utilized to achieve complete margin control.
*   **Adjunctive & Non-Surgical Options:** In recurrent or complex cases, treatments such as topical imiquimod, combined photodynamic therapy following CO2 laser, and postoperative [[radiation therapy]] have been employed.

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
