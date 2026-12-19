---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 921
---
# Mycosis Fungoides

**Mycosis fungoides** is the most common form of **Cutaneous T-cell lymphoma** (CTCL). It is characterized by the neoplastic proliferation of mature **CD4+ T cells** that preferentially home to and infiltrate the **skin**. 

#### **Epidemiology**
* **Age:** Predominantly affects adults and the elderly.
* **Site of involvement:** Primarily limited to the **skin** in early stages, but can disseminate to **[[lymph nodes]]** and other solid organs in advanced stages.

---

#### **Clinical Stages**
The clinical manifestation of **mycosis fungoides** typically progresses through three distinct, sequential phases.

| **Stage** | **Alternate Name** | **Clinical Presentation** |
| :--- | :--- | :--- |
| **Stage 1** | **Patch stage** (Premycotic stage) | Erythematous, red-brown, scaly, and highly pruritic lesions. Often clinically mimics benign inflammatory dermatoses like **[[Acute Eczematous Dermatitis\|eczema]]** or **[[psoriasis]]**. |
| **Stage 2** | **Plaque stage** (Infiltrative stage) | Lesions evolve into slightly elevated, bluish-red, firm, and localized plaques. |
| **Stage 3** | **Tumor stage** (Fungoid stage) | Characterized by the development of large red-brown nodules or tumor masses that frequently undergo ulceration. |

---

#### **Microscopic and Histopathological Features**
> [!warning] Diagram Alert
> Microscopic illustration showing epidermal infiltration of atypical lymphocytes forming Pautrier microabscesses and cells with cerebriform nuclei in the dermis

* **Epidermotropism:** Neoplastic **[[T cells]]** infiltrate the **[[epidermis]]** and upper **dermis**.
* **Pautrier microabscesses:** A hallmark diagnostic finding consisting of characteristic small, focal aggregates or clusters of neoplastic cells within the **epidermis**.
* **[[Mycosis Fungoides|Sézary cells]]:** The atypical neoplastic **[[lymphocytes]]** feature a characteristic **cerebriform nucleus** (a nucleus with marked irregular infoldings of the nuclear membrane, resembling the surface of the brain).

#### **Immunophenotype (Tumor Markers)**
The neoplastic cells express mature **T-cell markers**:
* **Positive for:** **CD2**, **CD3**, **CD4** (T-helper phenotype), and **CD5**.
* **Negative for:** **TdT** (distinguishing it from immature precursor T-cell neoplasms).

---

#### **Complications and Progression**

**[[Sézary Syndrome]]**
This is the advanced, leukemic phase of **mycosis fungoides**. 
* **Pathogenesis:** The neoplastic **CD4+ T cells** escape the **skin** and spread to involve the **[[Acute Myeloid Leukemia#Peripheral Blood|peripheral blood]]**.
* **Clinical Presentation:** Manifests systemically as a generalized, severe **[[erythroderma]]** (diffuse redness and scaling of the entire skin).
* **Peripheral Smear:** Shows circulating **Sézary cells** (atypical lymphocytes with highly folded, **cerebriform nuclei**).

---

#### **Mnemonics**
**"PPT"** for the stages of Mycosis Fungoides:
* **P**atch
* **P**laque
* **T**umor 

**"My 4 Brainy Paws"** to remember the key features:
* **My**: **Mycosis fungoides**
* **4**: **CD4+ T cells**
* **Brainy**: **Cerebriform nuclei** (brain-like)
* **Paws**: **Pautrier microabscesses**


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
