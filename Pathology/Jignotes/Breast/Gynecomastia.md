---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 843
---

# Gynecomastia

Gynecomastia, also referred to as hypertrophy of the male breast, is defined as the benign enlargement of the male breast. 

### Clinical Presentation
* It may present as a unilateral or bilateral breast enlargement.
* The classical clinical manifestation is a palpable subareolar swelling.

> [!warning] Diagram Alert
> Illustration showing unilateral and bilateral subareolar swelling in a male patient representing gynecomastia

### Etiology and Pathogenesis
The development of gynecomastia is predominantly linked to an imbalance between estrogen and androgen action, leading to relative or absolute hyperestrinism. The salient causes include:

* **Idiopathic:** In many cases, no specific underlying cause is identified.
* **Hyperestrinism:** Conditions that increase estrogen levels or decrease androgen metabolism, such as cirrhosis and functioning [[testicular tumours]].
* **Genetic Syndromes:** Classically associated with [[Klinefelter syndrome]].
* **[[Hepatocellular Carcinoma#Paraneoplastic Syndromes|Paraneoplastic Syndromes]]:** It can occur as an ectopic hormone production effect, notably seen in large cell carcinoma of the [[lung]].
* **Pharmacological Agents:** Several drug classes are notorious for inducing this condition, including:
  * [[Anabolic steroids]]
  * [[Cimetidine]]
  * [[Omeprazole]]
  * Antipsychotics

### Mnemonic to Remember Causes
Remember the mnemonic **"MACK"** to recall the major etiologies of gynecomastia:
* **M**edications (cimetidine, omeprazole, antipsychotics, anabolic steroids)
* **A**bnormal liver function (cirrhosis leading to hyperestrinism)
* **C**arcinomas and Tumors (Functioning testicular tumours, large cell carcinoma of the lung)
* **K**linefelter syndrome

### Summary Table

| Category | Key Associations / Examples |
| :--- | :--- |
| **Presentation** | Unilateral or bilateral subareolar swelling |
| **Systemic Diseases** | Cirrhosis |
| **Genetic Disorders** | Klinefelter syndrome |
| **Neoplasms** | Functioning testicular tumours, Large cell carcinoma of the lung |
| **Drugs** | Anabolic steroids, Cimetidine, Omeprazole, Antipsychotics |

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
