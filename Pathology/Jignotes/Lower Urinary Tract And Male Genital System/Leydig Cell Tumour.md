---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 769
---

# Leydig Cell Tumour

**Overview**
A Leydig cell tumour (also known as an interstitial cell tumour) is an uncommon, usually benign neoplasm belonging to the group of sex cord-stromal tumours of the testis. It is derived from and morphologically resembles normal testicular interstitial cells (Leydig cells). 

**Epidemiology**
* **Incidence:** Quite uncommon, comprising a very small percentage of all [[testicular tumours]].
* **Age Distribution:** Can occur at any age, but most frequently presents in patients between **20 to 50 years of age**.

---

### Pathophysiology and Clinical Features

These tumours are classically functional and capable of secreting various hormones, which directly drive the clinical presentation of the patient. 

* **Hormone Production:** Characteristically secrete androgen, but may also secrete oestrogen, and rarely [[Topical and Systemic Corticosteroids|corticosteroids]].
* **Pre-pubertal Males (Children):** Excess androgen production characteristically leads to **[[precocious puberty]]**.
* **Adult Males:** Excess oestrogen (or androgen-to-oestrogen peripheral conversion) commonly results in **[[gynecomastia]]** and other feminizing features. 
* **Syndromic Association:** While generally sporadic and unilateral, bilateral tumours can occur and are typically seen in patients with **congenital adrenogenital syndrome**.

| Patient Population | Key Hormonal Effect | Clinical Presentation |
| :--- | :--- | :--- |
| **Children** | High androgen levels | precocious puberty |
| **Adults** | High oestrogen levels | gynecomastia, loss of libido |

---

### Morphologic Features

> [!warning] Diagram Alert
> Gross and microscopic illustration of a Leydig cell tumour showing the golden-brown nodule grossly and the characteristic Reinke crystals inside the eosinophilic cytoplasm microscopically.

#### Gross Pathology
* **Size and Shape:** Typically presents as a small, well-demarcated, and lobulated nodule, usually measuring **< 5 cm in diameter**.
* **Colour:** The cut surface has a highly characteristic **homogeneously yellowish, golden brown, or brown** appearance.
* **Composition:** The distinct colour is primarily attributed to the presence of intracellular lipofuscin and lipid content.

#### Microscopic Pathology (Histology)
* **Architecture:** The tumour is composed of solid sheets and cords of cells that closely resemble normal [[Leydig cells]].
* **Cytology:** The individual tumour cells are polyhedral with **abundant eosinophilic cytoplasm** and a small, centrally located nucleus.
* **Diagnostic Inclusions:**
  1.  **Reinke's crystals (or crystalloids):** These are pathognomonic, rod-shaped intracytoplasmic inclusions found in the tumour cells.
  2.  **lipofuscin pigment:** Often seen within the cytoplasm, contributing to the macroscopic golden-brown colour.

---

### Mnemonic for Quick Recall

To remember the key features of a **LEYDIG** Cell Tumour:
* **L** – **lipofuscin** pigment causes the golden-brown colour.
* **E** – **eosinophilic cytoplasm** is abundant.
* **Y** – **Yellow-brown** gross appearance.
* **D** – **Derived** from testicular interstitial cells.
* **I** – **Inclusions** inside the cell are the pathognomonic **Reinke's crystals**.
* **G** – **gynecomastia** in adults (due to oestrogen) / Growth (precocious puberty in kids).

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
