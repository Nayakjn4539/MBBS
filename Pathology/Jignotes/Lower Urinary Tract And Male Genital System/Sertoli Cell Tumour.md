---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 770
---

# Sertoli Cell Tumour

### Sertoli Cell Tumour (Androblastoma)

**Sertoli cell tumour** (also known as **Androblastoma**) is a rare primary testicular neoplasm that belongs to the group of **sex cord-stromal tumours** of the testis. 

#### 1. General Characteristics
*   **Incidence:** It is a very rare testicular tumour.
*   **Biologic Behaviour:** The vast majority of these tumours are **[[Ciliary body tumors#Benign Tumours|benign tumours]]**.
*   **Cell of Origin:** Derived from the [[Sertoli cells]], which normally line the seminiferous tubules and support [[spermatogenesis]].

#### 2. Clinical Features
*   **Presentation:** They are usually **clinically silent**.
*   **Endocrine Manifestations:** Some tumours may be functionally active and are occasionally associated with **hormonal effects** (e.g., elaborating androgens or estrogens, which can lead to manifestations like gynaecomastia or precocious puberty).

#### 3. Microscopic Pathology
The diagnosis heavily relies on identifying the characteristic histological patterns that attempt to recapitulate normal testicular architecture:
*   **Architecture:** The tumour is classically comprised of **tubules**. The cells are arranged in distinct **cords** or **trabeculae**. 
*   **Cellular Morphology:** The neoplastic cells are predominantly **tall, columnar cells**.
*   **Overall Appearance:** The morphological arrangement strongly resembles **immature seminiferous tubules**.

> [!warning] Diagram Alert
> microscopic view of sertoli cell tumour showing tall columnar cells arranged in tubules and cords mimicking immature seminiferous tubules

#### 4. Tumour Markers
*   **[[Inhibin]]**: Sertoli cell tumours characteristically express the tumour marker Inhibin.

#### 5. Comparison: Sertoli Cell Tumour vs. Leydig Cell Tumour
To master the sex cord-stromal tumours for exams, it is crucial to differentiate Sertoli cell tumours from Leydig cell tumours. 

| Feature | Sertoli Cell Tumour (Androblastoma) | Leydig Cell Tumour |
| :--- | :--- | :--- |
| **Origin** | Sertoli cells (Tubular lining) | Normal testicular interstitial cells |
| **Microscopy** | Tall, columnar cells forming tubules, cords, or trabeculae | Nests of cells with intracytoplasmic inclusions |
| **Key Histologic Finding** | Resembles immature seminiferous tubules | Presence of **Reinke's crystalloids** and lipofuscin |
| **Tumour Marker** | Inhibin | Inhibin |
| **Clinical/Gross** | Usually clinically silent | Well-defined nodules (< 5 cm) with characteristic golden brown colour |

#### 💡 Mnemonic for Sertoli Cell Tumour
To remember the key features, use the mnemonic **"S-C-T"**:
*   **S** – **S**ilent clinically / **S**ex cord-stromal origin
*   **C** – **C**olumnar cells in **C**ords
*   **T** – **T**ubules (mimicking immature seminiferous tubules)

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
