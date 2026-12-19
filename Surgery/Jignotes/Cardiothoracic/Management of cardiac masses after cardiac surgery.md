---
status: pending
tags: []
subject: Surgery
topic: Cardiothoracic
up: 230
---

# Management of cardiac masses after cardiac surgery

Based on the provided sources, here are the medical notes regarding the management of cardiac and thoracic masses, including those relevant to the cardiothoracic context.

### **Management of Cardiac and Thoracic Masses**

#### **1. Intracardiac Masses: Myxoma**
Cardiac tumors are rare, but when present, the **myxoma** is the most common benign primary tumor of the heart.

*   **Localization:**
    *   Predominantly located in the **left atrium (LA)**.
*   **Diagnosis:**
    *   Transthoracic echocardiography is the primary imaging modality used to visualize the mass.
    *   Shows a mobile mass within the atrium.
    *   Transoesophageal echocardiography (TOE) may be used for better definition in unstable patients or complex cases.
*   **Associated Syndromes:**
    *   **Carney complex:** A syndrome characterized by the triad of:
        1.  Myxomas (cardiac and extracardiac).
        2.  Spotty pigmentation (lentigines).
        3.  Endocrine overactivity.
*   **Management:**
    *   Surgical excision is the standard treatment to prevent embolic events and obstruction.

#### **2. Mediastinal Masses**
The mediastinum contains vital structures and lymph nodes; pathology is often subdivided by anatomical compartment.

**A. Anatomical Subdivisions & Common Pathologies**

| Compartment | Location | Common Masses |
| :--- | :--- | :--- |
| **Anterior** | Retrosternal, anterior to heart/trachea | • [[Thymoma]]<br>• [[Lymphoma]]<br>• Germ cell tumour<br>• Thyroid/Parathyroid masses |
| **Middle** | Central chest (heart/great vessels) | • Cystic lesions<br>• Lymphoma<br>• Mesenchymal tumours |
| **Posterior** | Paravertebral gutters | • Neurogenic tumours<br>• Cystic lesions<br>• Mesenchymal tumours |

**B. Specific Mediastinal Tumours & Management**

*   **Thymoma:**
    *   Found in the anterior mediastinum.
    *   **Management:**
        *   **Large/Invasive:** Median sternotomy is performed to ensure complete resection.
        *   **Small/Myasthenia Gravis treatment:** Minimally invasive approaches such as **Video-assisted thoracoscopic surgery (VATS)** or a transcervical approach are used.
        *   **Robotic Surgery:** Increasingly used for anterior mediastinal tumours like thymomas.

*   **Germ cell tumour:**
    *   Most common site for extragonadal germ cell tumours is the **anterior mediastinum** (13% of mediastinal masses).
    *   **Classification:** Contains mesoderm, endoderm, and ectoderm elements.
    *   **Diagnosis:**
        *   Benign (75%): Dermoid cysts (usually in young adults).
        *   Malignant: Suspected if elevated serum [[Alpha Fetoprotein|alpha-fetoprotein]] (AFP), [[human chorionic gonadotropin]] (hCG), or carcinoembryonic antigen (CEA).
    *   **Treatment:**
        *   **Benign:** Surgical excision (best for dermoid cysts to prevent compression).
        *   **Malignant:** Initial chemotherapy. Surgical resection is considered if tumour markers normalize but a residual mass persists on CT. If markers remain high, further chemotherapy is indicated.

*   **Neurogenic tumours:**
    *   Arise from the sympathetic chain or peripheral nerves; prevalent in the **posterior mediastinum**.
    *   **Types:** Neuroblastoma (children), Schwannomas, Neurofibromas (adults, usually benign), Phaeochromocytoma (sympathetic chain).
    *   **Diagnosis:** Often incidental findings on chest radiography.
    *   **Treatment:** Excision is recommended, particularly if symptomatic. Small tumours can be removed via **VATS**; larger ones may require thoracotomy.

#### **3. Thoracic Aortic Aneurysms (Vascular Masses)**
Aneurysms present as expansile masses within the thorax and require differentiation from neoplasms.

*   **Locations:**
    *   **Ascending Aorta:** May involve the aortic root.
    *   **Aortic Arch:** Complex due to cerebral vessel involvement.
    *   **Descending Aorta:** Distal to the subclavian artery.
*   **Indications for Surgery:**
    *   **Ascending:** Diameter 4.5–5 cm, symptoms, or progressive aortic valve insufficiency.
    *   **Descending:** Diameter ~6 cm, symptoms, or acute enlargement.
*   **Surgical Management:**
    *   **[[Cardiopulmonary bypass]] (CPB):** Essential for open repair.
    *   **Root/Ascending Repair:**
        *   **Bentall’s operation:** Resection of aorta, annulus, and valve; replacement with a composite graft; reimplantation of coronary ostia.
        *   **Valve-sparing root surgery:** Remodelling (Yacoub) or Reimplantation (David) techniques to preserve the native valve.
    *   **Arch/Descending Repair:** May require circulatory arrest and cerebral protection. Endovascular stent grafts are increasingly used for descending aneurysms.

#### **4. Post-Surgical/Traumatic Mass Lesions**
Masses appearing *after* cardiac or thoracic surgery/trauma must be evaluated for complications.

*   **Pseudo-aneurysms:**
    *   May develop after trauma or surgery (e.g., at cannulation or suture sites).
    *   **Management:** May require surgical repair or radiological intervention.
*   **Neck Haematomas:**
    *   Following neck/thyroid surgery, blood accumulation can form a mass that obstructs the airway.
    *   **Management:** Immediate evacuation is necessary to prevent asphyxia.
*   **Mediastinal Masses (Post-Trauma):**
    *   Widening of the mediastinum on chest X-ray suggests **thoracic aortic disruption** or haematoma.
    *   **Investigation:** Transoesophageal echocardiography (TOE) or CT angiography.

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
