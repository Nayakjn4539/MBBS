---
status: pending
tags: []
subject: Gynaecology
topic: Gestational Trophoblastic Diseases
up: 312
---
# Epitheloid trophoblastic tumours

# Epithelioid Trophoblastic Tumors (ETT)

Epithelioid Trophoblastic Tumor (ETT) is a rare form of [[Gestational Trophoblastic Neoplasia]] (GTN). It is classified under nonmolar trophoblastic neoplasms, which are distinct from hydatidiform moles as they lack villi.

### Pathogenesis and Origin
*   **Cell of Origin:** ETT develops from **chorionic-type intermediate trophoblast**.
*   **Classification:** It falls under the category of nonmolar trophoblastic neoplasms, alongside [[choriocarcinoma]] and Placental Site Trophoblastic Tumor (PSTT).
*   **Differentiation:** These tumors are differentiated by the specific type of trophoblast they contain. ETT is distinct from choriocarcinoma (which involves syncytiotrophoblasts and cytotrophoblasts) and PSTT (which involves implantation-site intermediate trophoblast).

### Clinical Presentation
*   **Antecedent Pregnancy:** Like other GTNs, ETT almost always develops with or follows some form of recognized pregnancy.
    *   50% follow a [[hydatidiform mole]].
    *   25% follow a miscarriage or tubal pregnancy.
    *   25% develop after a preterm or term pregnancy.
*   **Symptoms:** The clinical presentation often mimics other forms of GTN, frequently presenting with irregular vaginal bleeding.

### Diagnosis
Diagnosis is often challenging due to the rarity of the tumor and the lack of tissue availability for pathological study in many cases.

*   **Serum Markers:** Diagnosis is usually initially suspected based on persistently elevated serum beta-hCG levels.
    *   **Note:** While syncytiotrophoblasts (predominant in choriocarcinoma) secrete high levels of hCG, intermediate trophoblasts (found in ETT and PSTT) secrete hCG but not to the same extent. Therefore, hCG levels in ETT are generally lower compared to choriocarcinoma.
*   **Imaging:** A search for local disease and [[metastasis]] is required, including:
    *   Transvaginal sonography.
    *   Chest [[Computed Tomographyscan|CT scan]] or radiograph.
    *   Brain and abdominopelvic CT scan or MR imaging.
*   **Histology:** Grossly, the tumor grows in a **nodular fashion**.

> [!warning] Diagram Alert
> Histological slide comparison showing Chorionic-type Intermediate Trophoblast cells in ETT versus the biphasic pattern of Choriocarcinoma

### Staging
ETT is staged clinically using the system of the **International Federation of Gynecology and Obstetrics (FIGO)**, which incorporates the **[[World Health Organization#World Health Organization|World Health Organization]] (WHO) prognostic index score**.

**Table: FIGO Staging for Gestational Trophoblastic Neoplasia**

| Stage | Description |
| :--- | :--- |
| **Stage I** | Disease confined to the [[uterus]]. |
| **Stage II** | GTN extends outside the uterus but is limited to the genital structures (adnexa, [[vagina]], broad ligament). |
| **Stage III** | GTN extends to the [[Anantomical development of lungs\|lungs]], with or without known genital tract involvement. |
| **Stage IV** | Disease at other metastatic sites (e.g., brain, liver, [[kidney]], or gastrointestinal tract). |

### Treatment and Management
The management of ETT differs significantly from choriocarcinoma due to its chemosensitivity profile.

#### 1. Surgery (Primary Treatment)
*   **Primary Therapy:** The primary treatment for ETT is **[[hysterectomy]]**.
*   **Reasoning:** Unlike choriocarcinoma, ETT is **relatively resistant to [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]]**. Therefore, surgical excision is the definitive management for localized disease.

#### 2. Chemotherapy
*   **Indications:** Approximately 25% of women with ETT will present with or develop metastatic disease.
*   **Regimen:** Patients with metastases are treated with **combination chemotherapy**.
*   **Follow-up:** Patients require long-term surveillance of hCG levels to detect recurrence.

### Prognosis
*   **Chemo-resistance:** ETT is less responsive to chemotherapy compared to other forms of GTN, making early surgical intervention critical.
*   **Metastasis:** The presence of metastasis typically warrants a high-risk classification and aggressive multidrug chemotherapy.

---
### Mnemonic for ETT
**"ETT"**
*   **E**pithelioid origin (Chorionic-type intermediate trophoblast)
*   **T**ough to treat with drugs (Chemo-resistant)
*   **T**ake it out (Hysterectomy is primary treatment)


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
