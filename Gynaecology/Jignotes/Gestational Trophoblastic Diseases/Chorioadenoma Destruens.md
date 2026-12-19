---
status: pending
tags: []
subject: Gynaecology
topic: Gestational Trophoblastic Diseases
up: 314
---

# Chorioadenoma Destruens

### Chorioadenoma Destruens (Invasive Mole)

**Chorioadenoma Destruens**, more commonly known in modern terminology as **[[Invasive Mole]]**, is a form of **[[Gestational Trophoblastic Disease]] (GTD)**. It represents a condition where a **[[Hydatidiform Mole]]** invades the **myometrium** or adjacent structures. It is locally aggressive but has a lower tendency to metastasize compared to **[[Choriocarcinoma]]**.

---

### **Pathology**

*   **Definition:** An invasive mole is a neoplasm of the **chorion** with malignant potential. It was previously known as *chorioadenoma destruens*.
*   **Key Histological Feature:** The defining characteristic is the presence of **chorionic villi** within the myometrium or blood vessels.
    *   This distinguishes it from **Choriocarcinoma**, which lacks villi and consists only of sheets of anaplastic trophoblasts.
*   **Invasion Pattern:**
    *   There is extensive tissue invasion by **[[trophoblast]]** and whole villi.
    *   Penetration occurs deep into the **myometrium**.
    *   It may involve the **peritoneum**, adjacent **[[Pelvic Fascia#Parametrium|parametrium]]**, or the **vaginal vault**.
*   **Metastasis:** While locally aggressive, it is less prone to distant metastasis than choriocarcinoma. However, metastases can occur, most commonly to the lungs or vagina.

> [!warning] Diagram Alert
> Histopathology of Invasive Mole showing chorionic villi invading myometrium vs Choriocarcinoma showing only trophoblastic cells

---

### **Clinical Features**

The clinical presentation often follows the evacuation of a molar pregnancy.

*   **Irregular Vaginal Bleeding:** The most common symptom is continuous or irregular bleeding per vaginum even after the evacuation of a mole.
*   **Uterine Subinvolution:** The uterus remains larger than expected for the postpartum/post-evacuation period.
*   **Abdominal Pain:** May be due to deep myometrial invasion or intraperitoneal bleeding.
*   **Theca Lutein Cysts:** Persistence of **theca lutein cysts** on ovaries is a common feature.
*   **Complications:**
    *   **Uterine Perforation:** The invasive nature can lead to perforation of the uterine wall.
    *   **Intraperitoneal Hemorrhage:** Massive hemorrhage can occur due to perforation or erosion into uterine vessels.

---

### **Diagnosis**

Diagnosis is typically clinical and radiological, as histologic confirmation (myometrial biopsy) is rarely obtained without hysterectomy.

1.  **Serum Beta-hCG Levels:**
    *   Persistent elevation or plateauing of $\beta$-hCG levels following the evacuation of a hydatidiform mole.
    *   Rising titers after evacuation are highly suggestive.

2.  **Ultrasonography (USG) & Doppler:**
    *   **USG:** May show an enlarged uterus with focal cystic spaces in the myometrium.
    *   **Doppler:** Characteristic appearance of **cystic vascular spaces** showing **high-velocity, low-impedance flow** within the myometrium.
    *   Regression of these vascular masses is used to monitor treatment response.

3.  **Histopathology:**
    *   Confirmation requires demonstration of **chorionic villi** within the myometrium. This is usually seen only if a hysterectomy is performed.

---

### **Management**

The management falls under the protocols for **[[Gestational Trophoblastic Neoplasia]] (GTN)**.

#### **1. Chemotherapy**
*   **Indication:** This is the primary treatment modality for preserving fertility.
*   **Single-Agent Chemotherapy:** Most cases are low-risk and respond well to single agents.
    *   **[[Methotrexate]] (MTX):** The drug of choice. Often given with **Folinic Acid (Leucovorin)** rescue to minimize toxicity.
    *   **[[Actinomycin D]]:** Used if there is resistance to Methotrexate or in patients with hepatic dysfunction.
*   **Combination Chemotherapy:** Reserved for high-risk cases or resistance to single-agent therapy. Common regimen: **EMA-CO** (Etoposide, Methotrexate, Actinomycin D, Cyclophosphamide, Oncovin/Vincristine).

#### **2. Surgery**
*   **[[Hysterectomy]]:**
    *   Indicated if the patient has completed her family or if fertility is not desired.
    *   Emergency hysterectomy may be required for complications like **uterine perforation** or uncontrolled **hemorrhage**.
    *   Hysterectomy reduces the tumor burden and may reduce the number of chemotherapy courses required.

---

### **Follow-up**

Rigorous follow-up is essential to ensure cure and detect recurrence.

*   **Weekly hCG:** Monitor serum $\beta$-hCG levels weekly until they are normal for **3 consecutive weeks**.
*   **Monthly hCG:** Once normal, monitor levels monthly for **12 months** (usually 12 months for high risk/metastatic, 6 months often sufficient for low risk).
*   **Contraception:** Pregnancy should be avoided during the follow-up period (usually for 1 year) to prevent confusion with rising hCG levels from a new pregnancy.

---

### **Summary Table: Invasive Mole vs. Choriocarcinoma**

| Feature | **Invasive Mole (Chorioadenoma Destruens)** | **Choriocarcinoma** |
| :--- | :--- | :--- |
| **Origin** | Benign neoplasm with malignant potential | Malignant epithelial tumor |
| **Microscopy** | **Villi present** | **Villi absent** (sheets of anaplastic cells) |
| **Invasion** | Deep myometrial invasion | Systemic and local invasion |
| **Metastasis** | Less common (Vagina, Lung) | Very common and early (Lung, Brain, Liver) |
| **Treatment** | Chemotherapy / Hysterectomy | Chemotherapy |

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
