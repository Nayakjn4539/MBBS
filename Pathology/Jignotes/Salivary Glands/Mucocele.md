---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 560
---

# Mucocele

### Definition and Overview
A mucocele (also known as a mucous cyst or retention cyst) is a common, non-neoplastic tumour-like lesion of the [[oral cavity]]. It is characterized by the cystic dilatation of the minor salivary glands located within the oral mucosa. 

### Etiopathogenesis
The development of a mucocele is primarily related to the functional excess of epithelial mucin combined with local trauma or ductal obstruction. Based on the underlying mechanism, they are broadly classified into two pathophysiological types:

| Type | Mechanism | Epithelial Lining | Age Group |
| :--- | :--- | :--- | :--- |
| **Extravasation Mucocele** | Secondary to mechanical trauma (e.g., lip biting) causing rupture of the salivary duct and spillage of mucin into surrounding tissues. | **Absent** (Pseudocyst lined by granulation tissue). | More common in children and young adults. |
| **Retention Mucocele** | Secondary to obstruction of the salivary duct (e.g., by a sialolith, periductal scar, or tumour) leading to cystic dilatation. | **Present** (Lined by true epithelial lining). | More common in older adults. |

### Clinical Features
*   **Most Common Location:** Lower lip (frequently subjected to biting trauma).
*   **Other Sites:** Buccal mucosa, palate, tongue, and the floor of the mouth. 
*   **Presentation:** It presents as a painless, dome-shaped, fluctuant, and translucent or bluish cystic swelling. 
*   **Behavior:** The cyst often ruptures on distension, spilling its contents, and may subsequently recur if the underlying damaged salivary gland is not removed.

### Morphologic Features
#### Gross Pathology
*   Appears as a well-circumscribed, soft, fluctuant, cyst-like nodule containing viscous, clear, or slightly yellow gelatinous fluid (mucin).

#### Microscopic Pathology (Histopathology)
*   **Extravasation Type:** The spilled mucin elicits an inflammatory reaction due to mucous extravasation. The mucin pool is surrounded by a wall of granulation tissue containing numerous foamy macrophages (muciphages), neutrophils, and lymphocytes. A true epithelial lining is notably absent.
*   **Retention Type:** The cystic space is formed by a dilated duct and is lined by a true epithelial lining (cuboidal, columnar, or squamous metaplastic cells). The lumen contains inspissated mucin, and the surrounding connective tissue shows minimal inflammation unless secondarily infected.

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis of extravasation vs. retention mucoceles and a microscopic drawing showing a mucin pool surrounded by granulation tissue lacking an epithelial lining

### Special Variant: Ranula
A [[Surgery and complications of salivary gland disorders#Ranula|ranula]] is a specific, clinically distinct clinical variant of a mucocele. 
*   **Location:** It is characteristically a large mucocele located exclusively on the floor of the mouth (resembling the belly of a frog, *Rana*, hence the name).
*   **Origin:** Usually arises from the sublingual gland.
*   **Histology:** Unlike most oral mucoceles which are of the extravasation type, a classic ranula is typically a retention cyst and is lined by a true epithelial lining.
*   **Plunging Ranula:** A variant where the spilled mucin dissects through the mylohyoid muscle into the submandibular space, presenting as a swelling in the neck.

### Mnemonic
To easily recall the features of a Mucocele, remember **MUCIN**:
*   **M** - **M**ucous extravasation or retention
*   **U** - **U**nder the lower lip (most common site)
*   **C** - **C**ystic dilatation of minor salivary glands
*   **I** - **I**nflammatory reaction (foamy macrophages/muciphages)
*   **N** - **N**o true epithelial lining in the most common (extravasation) type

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
