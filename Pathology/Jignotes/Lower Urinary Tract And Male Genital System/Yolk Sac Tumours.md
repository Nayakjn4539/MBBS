---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 764
---

# Yolk Sac Tumours

### Yolk Sac Tumour of the Testis
**Synonyms:** Endodermal sinus tumour, Orchioblastoma, Infantile embryonal carcinoma.

#### Epidemiology and Clinical Profile
*   **Age Group:** It is the most common primary testicular tumour in infants and young children (typically under 3 to 4 years of age). In this paediatric population, it carries a very good prognosis.
*   **In Adults:** A pure yolk sac tumour is extremely rare in adults. However, yolk sac elements are frequently seen as a major component (present in up to 40%) within a mixed germ cell tumour of the testis.
*   **Clinical Presentation:** Usually presents as a painless enlargement of the testicle or as a palpable scrotal mass.

#### Gross Morphology
*   **Appearance:** The tumour is typically non-encapsulated, soft, and fleshy.
*   **Colour:** Homogeneous, yellow-white, and pale in appearance.
*   **Texture:** Often exhibits a mucoid or mucinous consistency.
*   **Secondary Changes:** Prominent areas of [[haemorrhage]], [[Tissue Necrosis|necrosis]], and microcyst formation are extremely common upon sectioning.

> [!warning] Diagram Alert
> gross pathology of a sectioned testis showing a pale yellow-white soft mucoid tumour replacing the normal testicular parenchyma with scattered areas of haemorrhage and cystic spaces

#### Microscopic Features
The histological appearance of a yolk sac tumour is highly variable and complex but features highly characteristic pathognomonic structures.

*   **Architectural Patterns:** The neoplastic cells can arrange themselves in a variety of patterns ranging from a loose, reticular (lace-like) network to tubular, tubulopapillary, microcystic, or solid arrangements.
*   **Cellular Morphology:** The neoplastic germ cells are flattened to cuboidal epithelial cells featuring clear to vacuolated cytoplasm and a prominent [[nucleus]].
*   **Pathognomonic Structures:**
    1.  **Schiller-Duval bodies:** Present in about 50% of tumours. These are distinct perivascular structures resembling primitive glomeruli or the endodermal sinuses of the rat placenta. They consist of a central blood vessel (mesodermal core) surrounded by tumour cells arranged in both visceral and parietal layers.
    2.  **Hyaline globules:** Abundant intracellular and extracellular eosinophilic, PAS-positive hyaline globules. These droplets are proteinaceous accumulations composed heavily of tumour markers.

> [!warning] Diagram Alert
> microscopic view showing a schiller-duval body with a central fibrovascular core lined by cuboidal tumour cells projecting into a cystic space lined by flat cells resembling a primitive glomerulus

#### Diagnostic Biomarkers

| Biomarker | Diagnostic Significance |
| :--- | :--- |
| **[[Alpha Fetoprotein\|Alpha-fetoprotein]] ([[Acute flaccid paralysis\|AFP]])** | Elevated in 100% of pure yolk sac tumours. Highly specific marker used for both initial diagnosis and monitoring therapeutic response or disease recurrence. Present within the hyaline globules. |
| **Alpha-1-antitrypsin** | Frequently positive and localized within the characteristic hyaline globules. |
| **[[Human chorionic gonadotropin]] (hCG)** | Characteristically **negative** in pure tumours (unless part of a mixed germ cell tumour containing [[choriocarcinoma]] or isolated syncytiotrophoblasts). |

#### Mnemonic to Remember Yolk Sac Tumours
**YOLK SAC**
*   **Y** - **Y**oung children (most common testicular tumour in boys < 3 years)
*   **O** - **O**rchioblastoma (synonym)
*   **L** - **L**ace-like (reticular) histological pattern
*   **K** - **K**ids have an excellent prognosis
*   **S** - **S**chiller-Duval bodies (Glomeruloid-like structures)
*   **A** - **A**FP elevated (100% of cases)
*   **C** - **C**uboidal cells with **C**lear cytoplasm and **C**ysts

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
