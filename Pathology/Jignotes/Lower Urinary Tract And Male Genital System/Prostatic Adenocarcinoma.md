---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 776
---

# Prostatic Adenocarcinoma

**Prostatic Adenocarcinoma** is the most common form of visceral cancer and the second leading cause of cancer-related death in males. It typically affects men over the age of 50 years and its incidence increases with advancing age.

#### Aetiopathogenesis and Risk Factors
The development of prostatic carcinoma involves a complex interplay of hormonal, genetic, and environmental factors:
*   **Hormones (Androgens):** Tumor growth is dependent on [[androgens]] (primarily [[dihydrotestosterone]] or DHT). Castration or treatment with [[antiandrogens]] inhibits tumor growth, highlighting their role in sustaining the neoplasm.
*   **Genetic Factors:**
    *   Germline mutations of the **BRCA2** gene are associated with a 20-fold increased risk.
    *   Mutations and deletions that activate the **PI3K/AKT signalling pathway** are frequently involved.
    *   Amplification of the **8q24 locus** containing the **MYC oncogene**, as well as deletions affecting the **PTEN**, **P53**, and **RB tumor suppressor genes**.
*   **Precursor Lesion:** **[[Prostatic intraepithelial neoplasia]]** (PIN) is a well-known precursor lesion often found in close association with invasive carcinoma.

#### Gross Morphology
*   **Location:** The majority of tumors (approx. 70%) arise in the **peripheral zone** of the posterior lobe of the [[prostate gland]]. This superficial location makes them easily palpable on **digital rectal examination** (DRE).
*   **Size and Consistency:** The prostate may be enlarged, normal-sized, or smaller than normal. The tumor mass is characteristically **hard and fixed**.
*   **Cut Surface:** Shows homogeneous, fibrous, and yellowish irregular areas that lack the spongy, honey-combed appearance of [[benign prostatic hyperplasia]].
*   **Local Invasion:** The tumor frequently extends into the [[seminal vesicles]], adjacent soft tissues, and the wall of the [[urinary bladder]].

#### Microscopic Features
*   **Glandular Architecture:** Shows small, crowded **microacini** infiltrating the prostatic stroma. The malignant glands are characteristically smaller, lack branching, and lack papillary infoldings.
*   **Cellular Details:** The glands are lined by a **single layer of cuboidal to low columnar cells**. The outer **basal cell layer** (which is normally present in benign and hyperplastic glands) is characteristically **absent**.
*   **Tumor Cells:** Cells may be clear, hyperchromatic, or eosinophilic (granular), often exhibiting large vesicular nuclei with **prominent nucleoli**.
*   **Invasion:** Early and frequent **perineural invasion** (invasion into intraprostatic perineural spaces) is a hallmark diagnostic feature.

#### Gleason Grading System
The **Gleason grading system** is the standard for grading prostatic adenocarcinoma. It is based purely on the **glandular architectural patterns** and the relationship of the tumor cells with the stroma, *not* on nuclear atypia.
*   **Scoring Method:** Assessed at low power. Score = Primary dominant pattern + Secondary dominant pattern. (If only one pattern is present, the number is doubled). 
*   **Patterns (1 to 5):**
    *   Pattern 1: Small, uniform, discrete well-formed glands.
    *   Pattern 5: No gland formation (solid sheets/cords) or comedonecrosis.
*   **Gleason Grade Groups:**
    *   **Grade 1 (Score 3+3=6):** Only individual discrete well-formed glands.
    *   **Grade 2 (Score 3+4=7):** Predominantly well-formed glands + lesser poorly formed glands. (Better prognosis than 4+3).
    *   **Grade 3 (Score 4+3=7):** Predominantly poorly formed glands + lesser well-formed glands.
    *   **Grade 4 (Score 4+4=8 or 3+5=8 or 5+3=8):** Only poorly formed/fused/cribriform glands.
    *   **Grade 5 (Score 9-10):** Lacks gland formation, with necrosis.

#### Spread and Metastasis
1.  **Direct Extension:** Infiltrates the prostatic capsule, seminal vesicles, and the base of the urinary bladder.
2.  **Lymphatic Spread:** Initially spreads to the regional pelvic nodes (obturator and iliac [[lymph nodes]]).
3.  **Haematogenous Spread:** Most commonly metastasizes to the **bones**, specifically the axial skeleton (lumbar spine, pelvis, and ribs) via the paravertebral venous plexus (retrograde metastasis). These bone metastases are characteristically **osteoblastic** (radiodense).

#### Diagnosis and Tumor Markers
*   **Digital Rectal Examination (DRE):** Palpation of a hard, fixed nodule in the posterior lobe.
*   **Transrectal Ultrasonography (TRUS):** Used with guided core needle biopsy to confirm the histological diagnosis.
*   **Radiology:** Skeletal survey or radionuclide bone scanning for detection of osteoblastic metastasis.
*   **Tumor Markers:**
    *   **Prostate-specific antigen (PSA):** A glycoprotein secreted by prostatic epithelium. Normal levels are 0–4 ng/mL. Levels >10 ng/mL are highly diagnostic, though elevations can occur in [[prostatitis]] and benign prostatic hyperplasia. PSA is extremely useful in evaluating the response to therapy and detecting recurrence.
    *   **Prostatic acid phosphatase (PAP):** Elevated in cases where the tumor has breached the capsule or metastasized.
    *   **AMACR (alpha methylacyl-CoA racemase):** An enzyme involved in beta-oxidation of branched amino acids, characteristically upregulated in prostate cancer cells. Used as a positive immunohistochemical marker.
    *   **PCA3:** A noncoding RNA gene on chromosome 9q, overexpressed in >90% of prostatic carcinomas. Can be detected in urine samples after prostatic massage.

> [!warning] Diagram Alert
> Flowchart depicting the progression from Prostatic intraepithelial neoplasia (PIN) to Invasive Prostatic Adenocarcinoma, detailing genetic mutations like BRCA2, PTEN loss, and MYC amplification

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
