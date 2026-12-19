---
status: pending
tags: []
subject: Gynaecology
topic: Gestational Trophoblastic Diseases
up: 310
---


# Invasive Mole (Chorioadenoma Destruens)

### Definition and Classification
Invasive mole, previously known as **chorioadenoma destruens**, is a form of [[Gestational Trophoblastic Neoplasia]] (GTN). It is a locally aggressive tumor characterized by the invasion of the myometrium by extensive trophoblastic tissue and whole chorionic villi.

*   It is considered a malignant condition due to its ability to penetrate the uterine wall and, rarely, metastasize.
*   It typically develops from a complete hydatidiform mole (roughly 15-20% progression rate) or less frequently from a partial mole.

### Pathology
The defining histological feature of an invasive mole is the preservation of the **villous structure**. This distinguishes it from [[choriocarcinoma]], which lacks chorionic villi.

*   **Gross Appearance:** The tumor appears as a hemorrhagic mass eroding into the uterine wall. It may be cystic or solid.
*   **Microscopic Features:**
    *   Presence of **whole chorionic villi**.
    *   Excessive proliferation of both cytotrophoblasts and syncytiotrophoblasts.
    *   Extensive invasion into the myometrium.
    *   Penetration of blood vessels.
*   **Extent of Invasion:**
    *   The tumor can penetrate the entire thickness of the uterine wall.
    *   It may involve the peritoneum, adjacent [[Pelvic Fascia#Parametrium|parametrium]], or the vaginal vault.

> [!warning] Diagram Alert
> Cross section of the uterus showing a hemorrhagic mass penetrating the myometrium with villous structures visible, distinguishing it from the necrosis of choriocarcinoma

### Clinical Features
The clinical presentation often mimics incomplete abortion or missed abortion.

*   **Vaginal Bleeding:** The most common symptom. It manifests as irregular, continuous bleeding following the evacuation of a molar pregnancy.
*   **Uterine Subinvolution:** The [[uterus]] remains larger than expected for the postpartum period due to the expanding tumor volume and retained blood.
*   **Abdominal Pain:** Caused by deep myometrial invasion, [[uterine perforation]], or intraperitoneal hemorrhage.
*   **Persistent Theca Lutein Cysts:** Ovarian cysts may fail to regress or may enlarge due to sustained high levels of [[human chorionic gonadotropin]] (hCG).
*   **Metastasis:** Although less prone to metastasis than choriocarcinoma, embolization of villi can occur, most commonly to the:
    *   Lungs (symptoms: cough, hemoptysis).
    *   [[Vagina]] (symptoms: purple hemorrhagic nodules).

### Diagnosis
Diagnosis is primarily clinical and biochemical, as histological confirmation is rarely available unless a [[hysterectomy]] is performed.

**1. Biochemical Analysis**
*   **Serum Beta-hCG:** Persistently elevated or rising levels of beta-hCG following molar evacuation is the hallmark.
*   **Criteria for GTN:** Diagnosis is based on the FIGO criteria for postmolar GTN (e.g., plateauing or rising hCG levels over several weeks).

**2. Imaging Modalities**
*   **Transvaginal Ultrasonography (TVS):**
    *   Shows an echogenic mass within the myometrium.
    *   **Doppler Ultrasonography:** Reveals cystic vascular spaces with **high-velocity, low-impedance flow**, characteristic of invasive disease.
*   **Magnetic Resonance Imaging (MRI):**
    *   Provides superior visualization of the depth of myometrial invasion and parametrial extension.
    *   Useful in complicated cases or when uterine perforation is suspected.

### Differential Diagnosis: Invasive Mole vs. Choriocarcinoma

| Feature | Invasive Mole | Choriocarcinoma |
| :--- | :--- | :--- |
| **Histology** | **Chorionic Villi** are present | **Absent** chorionic villi (sheets of anaplastic trophoblasts) |
| **Invasion** | Deep myometrial invasion; locally aggressive | deeply invasive; early vascular invasion |
| **Metastasis** | Less common; rarely distant | Very common (early hematogenous spread to lungs/brain) |
| **Precedent** | Almost always follows a [[hydatidiform mole]] | Can follow mole, abortion, or term pregnancy |

### Complications
*   **Uterine Perforation:** The invasive villi can erode through the uterine serosa, leading to hemoperitoneum.
*   **Hemorrhage:** Massive intraperitoneal or vaginal hemorrhage due to vascular erosion.
*   **Infection:** Secondary to necrosis or perforation.

### Management
Management is based on the classification of the disease (Low-risk vs. High-risk GTN) and the patient's desire for fertility.

**1. Chemotherapy (Primary Treatment)**
*   Invasive mole is highly sensitive to chemotherapy.
*   **Single-Agent Chemotherapy:** Usually sufficient as invasive moles often fall into the low-risk GTN category.
    *   **Drugs:** [[Methotrexate]] or [[Actinomycin D]].
    *   **Success Rate:** Remission rates are excellent (~100% in low-risk disease).

**2. Surgical Management**
*   **Hysterectomy:**
    *   Indicated in patients who have completed their family or do not desire fertility.
    *   Performed in emergencies such as uterine perforation or uncontrolled hemorrhage.
    *   It reduces the total tumor burden and the amount of chemotherapy required but does not eliminate the need for follow-up.

### Mnemonics
**"VILLI"** for Invasive Mole characteristics:
*   **V** - **Villi** present (Key differentiator from Choriocarcinoma)
*   **I** - **Invades** Myometrium
*   **L** - **Locally** aggressive
*   **L** - **Low** metastasis risk compared to Choriocarcinoma
*   **I** - **Indicated** treatment is usually Methotrexate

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
