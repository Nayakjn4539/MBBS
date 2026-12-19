---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 823
---
# Yolk Sac Tumours of Ovary

### General Features & Epidemiology
The yolk sac tumour, also known as the endodermal sinus tumour, is a highly malignant and rapidly growing neoplasm of the ovary. 
* It is the second most common ovarian germ cell tumour.
* **Age Group:** It most frequently affects children and young women. 
* **Laterality:** It is usually unilateral but has the potential to metastasise to the contralateral ovary.
* **Associations:** It is often found in combination with other germ cell tumours (as a mixed germ cell tumour) rather than in its pure form.

### Tumour Markers
The biochemical profile of this tumour is highly characteristic and clinically useful for both diagnosis and monitoring the response to therapy.
* **[[Alpha Fetoprotein|Alpha-fetoprotein]] ([[Acute flaccid paralysis|AFP]]):** Markedly elevated in the serum. 
* **Alpha-1-antitrypsin:** Also frequently elevated.

### Morphologic Features
#### Gross Pathology
* **Appearance:** The tumour generally presents as a solid, unencapsulated mass.
* **Cut Surface:** Shows prominent areas of cystic degeneration, along with extensive secondary changes like [[haemorrhage]] and [[Tissue Necrosis|necrosis]].

#### Microscopic Pathology
The histological appearance is highly variable but contains pathognomonic elements:
* **Cellular Morphology:** The tumour cells are typically flattened to cuboidal, featuring clear to vacuolated cytoplasm.
* **Architectural Patterns:** The cells grow in a wide variety of patterns, ranging from loose, lace-like (reticular) networks to tubular, tubulopapillary, and solid sheets. 
* **Schiller-Duval bodies:** These are the histological hallmark of the yolk sac tumour. They are distinct perivascular structures featuring a central blood vessel (mesodermal core) surrounded by anaplastic embryonal germ cells arranged in visceral and parietal layers, resembling a glomerulus. They mimic the endodermal sinuses of the rat placenta.
* **Hyaline globules:** The stroma and cytoplasm frequently contain distinct intracellular and extracellular PAS-positive eosinophilic hyaline globules. These globules are secretory droplets composed of alpha-fetoprotein and alpha-1-antitrypsin.

> [!warning] Diagram Alert
> Microscopic illustration of a Schiller-Duval body showing a central fibrovascular core lined by malignant germ cells projecting into a crescentic clear space, alongside PAS-positive hyaline globules

### Genetics and Behaviour
* **Genetics:** Like many other germ cell tumours, it is strongly associated with the genetic abnormality isochromosome 12p, denoted as **i(12p)**.
* **Clinical Course:** It is highly aggressive and metastasises early via both lymphatic and haematogenous routes. Despite its aggressive nature, modern chemotherapy regimens have significantly improved the prognosis.

---

### Mnemonic for Yolk Sac Tumour
To remember the most important exam points, use the mnemonic **SAC**:
* **S** – **Schiller-Duval bodies** (glomeruloid-like structures)
* **A** – **AFP** & **Alpha-1-antitrypsin** (key tumour markers and components of hyaline globules)
* **C** – **Children** and young women (most commonly affected demographic)

---

### Summary Table

| Feature | Description |
| :--- | :--- |
| **Synonym** | Endodermal sinus tumour |
| **Age Group** | Children and young women |
| **Tumour Markers** | Alpha-fetoprotein (AFP), Alpha-1-antitrypsin |
| **Gross Appearance** | Solid mass with cystic degeneration, haemorrhage, and necrosis |
| **Histological Hallmark** | Schiller-Duval bodies |
| **Key Inclusions** | PAS-positive eosinophilic hyaline globules |
| **Prognosis** | Highly aggressive but chemosensitive |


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
