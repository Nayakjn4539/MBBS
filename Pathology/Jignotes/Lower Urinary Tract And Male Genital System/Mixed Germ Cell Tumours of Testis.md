---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 767
---

# Mixed Germ Cell Tumours of Testis

## Overview
*   Approximately 60% of all testicular germ cell tumours do not present as a single histological type but rather as a combination of two or more distinct tumour patterns.
*   These are classified under the broad clinical category of Non-seminomatous germ cell tumours (NSGCTs).
*   Even if a seminoma component is present alongside other elements, the entire tumour is treated clinically as a non-seminomatous tumour because the clinical behaviour and treatment response are dictated by the more aggressive non-seminomatous elements.

## Common Combinations
The combinations of different germ cell components can vary widely. The most frequently encountered mixtures include:
1.  **Teratocarcinoma:** A specific and common combination consisting of Teratoma and Embryonal carcinoma.
2.  **Seminoma and Embryonal carcinoma**
3.  **Embryonal carcinoma, Yolk sac tumour, and Teratoma**
4.  **[[Choriocarcinoma]]** mixed with any of the above (often highly aggressive).

> [!warning] Diagram Alert
> diagram illustrating a pie chart of common mixed germ cell tumour combinations and their relative frequencies

## Pathological Features

### Gross Morphology
*   The macroscopic appearance varies greatly depending on the predominant components present within the testicular mass.
*   Unlike pure seminomas, mixed tumours frequently distort the shape of the testis.
*   Typically, they present with a highly **variegated appearance**:
    *   **Solid, fleshy areas** (suggestive of Seminoma or Embryonal carcinoma)
    *   **Cystic, cartilaginous, or bony areas** (suggestive of Teratoma)
    *   Extensive **[[haemorrhage]] and [[Tissue Necrosis|necrosis]]** are extremely common, especially if Embryonal carcinoma or Choriocarcinoma elements are present.
*   They display a greater tendency to infiltrate the tunica albuginea, epididymis, spermatic cord, and scrotal sac.

### Microscopy
*   Displays a heterogeneous architectural pattern.
*   Distinct areas corresponding to the various admixed tumour types will be visible on histological examination (e.g., sheets of large clear cells of a seminoma adjacent to glandular primitive cells of an embryonal carcinoma, along with mature tissues like cartilage or squamous epithelium from a teratoma).

## Tumour Markers
Since these tumours contain multiple elements, they often secrete a mixture of [[tumour markers]]. Evaluating these polypeptides and enzymes in the blood is crucial for diagnosis, staging, and monitoring the response to therapy.

| Tumour Component | Associated Serum Marker |
| :--- | :--- |
| Yolk sac tumour | Elevated [[Alpha Fetoprotein\|Alpha-fetoprotein]] ([[Acute flaccid paralysis\|AFP]]) |
| Choriocarcinoma | Markedly elevated [[Human chorionic gonadotropin]] (hCG) |
| Embryonal carcinoma | Elevated hCG and/or AFP |
| Seminoma (with syncytiotrophoblasts)| Elevated hCG (in 15% of cases), Normal AFP |
| Any bulky/necrotic tumour | Elevated [[Lactate dehydrogenase]] ([[Lactate dehydrogenase\|LDH]]) |

> **Mnemonic to remember NSGCT markers: HEAL**
> **H** - hCG (from Choriocarcinoma/Embryonal)
> **E** - Embryonal carcinoma (can elevate both hCG and AFP)
> **A** - AFP (from Yolk sac tumour)
> **L** - LDH (Non-specific marker for overall tumour burden/tissue destruction)

## Clinical Features & Spread
*   **Presentation:** Typically present as a painless, firm enlargement of the testis. 
*   **Spread:** They metastasize much earlier and more aggressively than pure seminomas.
    *   **Lymphatic spread:** Spread initially to the retroperitoneal para-aortic lymph nodes, followed by mediastinal lymph nodes and supraclavicular lymph nodes.
    *   **Haematogenous spread:** Occurs early in the disease course. Commonly involves the [[Anantomical development of lungs|lungs]], liver, brain, and bones.
*   **Staging:** Because of their aggressive nature, the majority of patients present in Stage II (spread confined to retroperitoneal nodes) or Stage III (distant metastasis above the diaphragm or in visceral organs) at the time of diagnosis.

## Prognosis & Management
*   **Prognostic Rule:** The prognosis of a mixed germ cell tumour is **always based on the worst (most aggressive) component** present in the tissue sample, regardless of its proportion to the rest of the mass.
*   **Behavior:** Clinically much more aggressive than pure seminomatous germ cell tumours.
*   **Radiation Response:** They are **radioresistant** (unlike highly radiosensitive seminomas).
*   **Treatment Approach:** 
    *   Because of the risk of tumour spillage, biopsy is contraindicated; primary treatment involves a radical orchiectomy. 
    *   Because they do not respond well to radiation, systemic [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] combined with surgical excision of residual masses is the mainstay of treatment for advanced stages.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
