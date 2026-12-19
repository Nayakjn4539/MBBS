---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 619
---

# Hereditary Non-Polyposis Colon Cancer

# Hereditary Non-Polyposis Colorectal Cancer (HNPCC)

### Overview
Hereditary Nonpolyposis Colorectal Cancer (HNPCC), classically known as [[Lynch Syndrome|Lynch syndrome]], is an autosomal dominant condition characterized by an early onset of [[colorectal cancer]] as compared to sporadic cases. 
* It is classically defined clinically when colorectal cancer is seen in at least two generations of first-degree relatives before the age of 50 years.
* It occurs *without* the widespread polyposis characteristic of [[Familial adenomatous polyposis]] (FAP). 
* Despite the name suggesting a complete absence of adenomas, a few [[adenomatous polyps]] do develop in HNPCC patients, but they are significantly fewer in number.

### Aetiopathogenesis and Genetics
The fundamental defect in HNPCC lies in the inability to repair errors that naturally occur during DNA replication.

* **Genetic Mutation:** HNPCC is associated with germline mutations in DNA mismatch repair genes (MMR genes). 
* **Key Genes Involved:** The most commonly implicated genes are ***hMSH2 gene*** (located on chromosome 2) and ***hMLH1 gene*** (located on chromosome 3).
* **Pathogenesis:** These genes encode enzymes responsible for the repair of DNA sequence errors (mismatches) during normal DNA replication. A deficiency in mismatch repair enzymes leads to a high rate of mutations that rapidly accumulate in repetitive nucleotide regions.
* **Diagnostic Hallmark:** The accumulation of these errors in tandem repeat sequences is known as microsatellite instability (MSI). MSI is the most important molecular diagnostic feature of MMR-deficient tumours.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of HNPCC starting from germline MMR gene mutation to the development of microsatellite instability (MSI) and progression to colorectal carcinoma

### Clinicopathological Features
The clinical presentation and morphological characteristics of HNPCC differ slightly from sporadic colorectal carcinomas.

* **Anatomical Location:** The tumours predominantly arise in the right colon (proximal colon).
* **Histopathology:** Morphologically, the tumours frequently display a mucinous histology.
* **Tumour Behaviour:** Despite having mucinous features (which generally implies a worse prognosis in sporadic cancers), HNPCC-associated carcinomas tend to be relatively **nonaggressive** and typically have a better overall prognosis and survival rate compared to stage-matched sporadic colorectal cancers.
* **Response to Therapy:** Tumours with microsatellite instability generally show a highly favourable response to immune checkpoint inhibitors.

### Extracolonic Malignancies
Patients with Lynch syndrome carry a significantly elevated risk for several distinct extracolonic malignancies. 

* **[[Endometrial cancer]]** (Most common extracolonic tumour)
* **[[Ovarian cancer]]**
* **Stomach cancer** (Gastric adenocarcinoma)
* **Small intestine cancer**
* **Urinary bladder cancer**

> **Mnemonic for Lynch Syndrome Associated Cancers:** 
> **"CEO'S Bowel"**
> **C** - Colon cancer
> **E** - Endometrial cancer
> **O** - Ovarian cancer
> **S** - Stomach cancer / Small intestine cancer
> **Bowel** - Urinary bladder cancer & Bowel 

### Contrasting HNPCC with FAP
To properly evaluate inherited colonic cancer syndromes, it is vital to distinguish HNPCC from FAP.

| Feature | Lynch syndrome (HNPCC) | Familial adenomatous polyposis (FAP) |
| :--- | :--- | :--- |
| **Inheritance Pattern** | Autosomal dominant | Autosomal dominant |
| **Mutated Gene** | DNA mismatch repair genes (*hMLH1*, *hMSH2*) | *APC gene* (Tumour suppressor gene) |
| **Pathogenesis** | Microsatellite instability (MSI) | Adenoma-carcinoma sequence |
| **Polyp Burden** | Very few (usually < 10) | Hundreds to thousands (> 100) |
| **Predominant Site** | Right colon | Entire colon, predominantly left/rectosigmoid |
| **Key Extracolonic Cancers**| Endometrium, Ovary, Stomach | Osteoma, Thyroid cancer, [[Desmoid tumours]] |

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
