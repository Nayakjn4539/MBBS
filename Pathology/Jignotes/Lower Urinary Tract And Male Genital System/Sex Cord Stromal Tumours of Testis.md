---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 768
---
# Sex Cord Stromal Tumours of Testis

# Sex Cord-Stromal Tumours of Testis

Sex cord-stromal tumours originate from the sex cord-stromal components of the testis and constitute less than 5% of all [[testicular tumours]]. These tumours resemble the normal sex cord-stromal tissues of the testicle and are generally benign.

> [!warning] Diagram Alert
> Classification flowchart of testicular sex cord-stromal tumours including Leydig cell tumour, Sertoli cell tumour, and Granulosa cell tumour

### Classification
According to the [[World Health Organization#World Health Organization|World Health Organization]] classification, sex cord-stromal tumours are classified into the following main types:
1. [[Leydig cell tumour]]
2. [[Sertoli cell tumour]] (Androblastoma)
3. [[Granulosa Cell Tumours#Granulosa Cell Tumour|Granulosa cell tumour]]
4. Mixed forms

---

### Leydig Cell Tumour

These neoplasms are derived from and morphologically resemble normal testicular interstitial cells (Leydig cells).

*Clinical Features:*
*   They frequently produce androgen.
*   In children, the excess hormone production typically leads to [[precocious puberty]].
*   In adults, it commonly manifests as [[gynecomastia]].

*Gross Morphology:*
*   They typically form well-defined nodules that are usually less than 5 cm in diameter.
*   The cut surface exhibits a characteristic golden-brown colour.

*Microscopy:*
*   The tumour cells contain lipofuscin pigment and pathognomonic intracytoplasmic inclusions known as Reinke's crystals (or Reinke's crystalloids).

> **Mnemonic for Leydig Cell Tumour: "L-A-R-G-E"**
> *   **L**eydig cells / **L**ipofuscin
> *   **A**ndrogen producing
> *   **R**einke's crystals
> *   **G**olden-brown gross appearance / **G**ynecomastia in adults
> *   **E**arly puberty (precocious puberty in kids)

---

### Sertoli Cell Tumour (Androblastoma)

These are rare tumours derived from the Sertoli cells of the testis.

*Clinical Features:*
*   Unlike Leydig cell variants, Sertoli cell tumours are usually clinically silent.
*   However, they may occasionally be associated with hormonal effects.
*   The vast majority are benign.

*Microscopy:*
*   Histologically, the tumour is composed of cells arranged in tubules or cords, which closely resemble immature seminiferous tubules.

---

### Summary Table: Leydig vs. Sertoli Cell Tumours

| Feature | Leydig Cell Tumour | Sertoli Cell Tumour |
| :--- | :--- | :--- |
| **Origin** | Testicular interstitial cells | [[Sertoli cells]] |
| **Clinical Presentation** | Precocious puberty (children), gynecomastia (adults) | Usually clinically silent, rarely hormonal effects |
| **Secretions** | Usually produces androgen | May have hormonal effects but less common |
| **Gross Appearance**| Golden-brown, well-defined nodules (< 5 cm) | Usually solid, homogeneous |
| **Microscopic Hallmark**| Reinke's crystals and lipofuscin | Forms tubules or cords |
| **Behavior** | Usually benign | Usually benign |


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
