---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Rectum And Anus
up: 401
---
# Squamous Cell Carcinoma of the Anus

[[Squamous cell carcinoma]] (SCC) is the most common malignant tumour of the anal canal. Unlike rectal cancer (which is usually adenocarcinoma and treated primarily with surgery), anal SCC is distinct in its aetiology, lymphatic spread, and management, where chemoradiotherapy is the first-line treatment.

### Aetiology and Risk Factors
The development of anal SCC is strongly linked to viral infections and immunosuppression.

*   **[[Human Papilloma Virus]] (HPV):** Specifically high-risk types 16 and 18. This is a major causative factor.
*   **Immunosuppression:**
    *   [[HIV  AIDS|HIV infection]]: Increases risk significantly (17-fold increase in lymphoma, but also strongly associated with anal SCC).
    *   Post-transplant patients on immunosuppressive drugs.
*   **Sexual History:** Anoreceptive intercourse, particularly in men who have sex with men (MSM).
*   **Chronic Irritation:** Long-standing [[fistula-in-ano]], chronic dermatitis, or leukoplakia.
*   **Smoking:** A recognized cofactor for development.
*   **Premalignant Conditions:**
    *   **Anal Intraepithelial Neoplasia (AIN):** Also known as Bowen’s disease or squamous cell carcinoma in situ. It is associated with HPV. High-grade AIN (AIN III) is a precursor to invasive cancer.
    *   **Erythroplasia of Queyrat:** A red, velvety patch indicating carcinoma in situ.

### Clinical Features
Symptoms are often non-specific and frequently mistaken for benign conditions like [[haemorrhoids]], leading to delayed diagnosis.

**Symptoms:**
*   **Bleeding per rectum:** The most common symptom.
*   **Pain:** Often present, indicating infiltration.
*   **Mass:** Sensation of a lump in the anal region.
*   **Pruritus ani:** Itching around the anus.
*   **Discharge:** Mucus or purulent discharge.
*   **Incontinence:** Indicates involvement of the anal sphincter.

**Signs:**
*   **Ulceration:** Typical malignant ulcer with raised, everted edges.
*   **Induration:** The base of the growth feels hard/indurated on digital rectal examination.
*   **Inguinal Lymphadenopathy:** Palpable nodes in the groin due to lymphatic spread from the lower anal canal.

### Pathology and Spread
*   **Histology:** The majority are Squamous Cell Carcinomas. Other rare variants include Basaloid carcinoma (cloacogenic), Mucoepidermoid carcinoma, and Adenocarcinoma (usually from anal glands).
*   **Local Spread:** Spreads circumferentially and invades the anal sphincter, prostate, vagina, or bladder.
*   **Lymphatic Spread:**
    *   **Above the Dentate Line:** Drains to the internal iliac lymph nodes (pelvic nodes) and inferior mesenteric nodes.
    *   **Below the Dentate Line:** Drains to the **[[superficial inguinal lymph nodes]]**. This is a critical area to examine.
*   **Haematogenous Spread:** To the liver and lungs (less common than in colorectal cancer).

> [!warning] Diagram Alert
> coronal section of the anal canal showing the lymphatic drainage. Above the dentate line arrows going to pelvic/iliac nodes; below the dentate line arrows going to inguinal nodes

### Investigations
1.  **Digital Rectal Examination (DRE):** To assess the size, fixity, and sphincter involvement of the tumour.
2.  **Biopsy:** Essential for confirmation. Can be an incision biopsy or edge biopsy.
3.  **MRI Pelvis:** The investigation of choice (IOC) for local staging to assess tumour size and invasion into adjacent structures.
4.  **CT Thorax/Abdomen:** To rule out distant metastasis (liver/lungs).
5.  **PET-CT:** Useful for overall staging and detecting occult metastases.
6.  **Fine Needle Aspiration Cytology (FNAC):** Performed on palpable inguinal lymph nodes to confirm metastasis.

### Staging
Staging is based on the TNM classification.
*   **T1:** Tumour ≤ 2 cm.
*   **T2:** Tumour > 2 cm but ≤ 5 cm.
*   **T3:** Tumour > 5 cm.
*   **T4:** Tumour invades adjacent organs (e.g., vagina, urethra, bladder).
    *   *Note:* Invasion of the sphincter muscle alone is not T4.

### Management
Unlike rectal cancer, the primary treatment for anal squamous cell carcinoma is **non-operative**.

#### 1. Chemoradiotherapy (First Line)
The gold standard treatment is the **Nigro Protocol** (or Regime). Surgery is avoided to preserve the anal sphincter and continence.

*   **Regimen:**
    *   **Radiotherapy:** External beam radiation to the anal canal and inguinal lymph nodes.
    *   **Chemotherapy:** Given concurrently as a radiosensitizer.
        *   **[[5-Fluorouracil]] (5-FU)** + **[[Mitomycin C]]**.
*   **Outcome:** This approach results in a complete response in the majority of patients.

#### 2. Assessment of Response
Patients are reassessed after completion of chemoradiation (usually 6–8 weeks post-treatment).
*   **Complete Response:** Observation and surveillance.
*   **Residual Disease / Recurrence:** Biopsy confirmation is required.

#### 3. Surgical Management (Salvage Therapy)
Surgery is **NOT** the first-line treatment. It is indicated only for:
1.  **Residual tumour** after chemoradiotherapy.
2.  **Recurrent tumour** after initial complete response.
3.  Complications like severe incontinence or rectovaginal fistula destroyed by tumour/radiation.

*   **Procedure:** **[[Local Operations Of rectum|Abdominoperineal Resection]] (APR)**. This involves removal of the anus, rectum, and part of the sigmoid colon, resulting in a permanent end [[colostomy]].

#### 4. Management of Inguinal Nodes
*   **Clinically Palpable (N+):** Included in the radiation field. If residual nodes persist after treatment, **Inguinal Lymph Node Dissection** is performed.
*   **Clinically Negative (N0):** Prophylactic radiation to inguinal regions is often given due to the high risk of micrometastasis. Sentinel Lymph Node Biopsy (SLNB) may be considered.

### Differential Diagnosis
*   **Haemorrhoids** (Piles): Distinguish by DRE (piles are soft and collapsible unless thrombosed; cancer is hard/indurated).
*   **[[Anal Fissure]]:** Usually painful, but without a mass. Cancer typically has everted edges.
*   **Anorectal Abscess/Fistula:** May coexist or mimic cancer.
*   **[[Malignant Melanoma]] of Anus:** Rare, often pigmented (blue/black), prognosis is poor. Mistaken for thrombosed pile.
*   **Condyloma Acuminata:** Warts caused by HPV, can transform into SCC.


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
