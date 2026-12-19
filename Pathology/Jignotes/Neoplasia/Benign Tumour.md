---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 203
---

# Benign Tumour

### Definition and Biological Behavior
A Benign Tumour is a type of Neoplasm characterized by innocent microscopic and gross features. It grows as a cohesive, expansile mass that remains localized to its site of origin. It lacks the capacity to undergo Local Invasion (infiltrating or destroying adjacent normal tissue) and never undergoes [[Metastasis]] (spread to distant sites). Because they remain localized, they are generally amenable to surgical removal (enucleation) and have an excellent prognosis.

### Nomenclature (Naming Convention)
Benign tumours are generally named by attaching the suffix **"-oma"** to the cell or tissue of origin. The nomenclature is classified based on the cell type:

#### Tumours of Mesenchymal Origin
These are straightforward and directly follow the "-oma" rule:
*   **Fibrous tissue:** Fibroma
*   **Adipose tissue (fat):** [[Lipoma]]
*   **Cartilage:** [[Chondroma]]
*   **Bone:** Osteoma
*   **Smooth muscle:** [[Leiomyoma]]
*   **Skeletal muscle:** Rhabdomyoma
*   **Blood vessels:** Haemangioma

#### Tumours of Epithelial Origin
Naming is more complex and can be based on the cell of origin, microscopic architecture, or macroscopic (gross) appearance:
*   **Adenoma:** An epithelial neoplasm that either originates from glandular epithelium or forms glandular patterns microscopically, regardless of whether it produces secretion.
*   **Papilloma:** A benign epithelial neoplasm producing visible finger-like, warty, or exophytic projections from epithelial surfaces (e.g., Squamous papilloma).
*   **Cystadenoma:** A benign epithelial tumour that forms large, hollow cystic masses (commonly seen in the Ovary).
*   **Polyp:** Any neoplasm (benign or malignant) that produces a grossly visible projection above a mucosal surface and protrudes into the lumen (e.g., Adenomatous polyp of the colon).

> [!warning] Diagram Alert
> Illustration showing the macroscopic and microscopic differences between an adenoma, papilloma, cystadenoma, and an adenomatous polyp projecting into a lumen

### Key Morphological Characteristics
#### Gross Features
*   **Capsule:** Typically well-circumscribed and surrounded by a fibrous capsule. This capsule is a rim of compressed connective tissue derived from the native [[Pathogenesis of Atherosclerosis|extracellular matrix]] reacting to the hypoxic stress of the expanding tumour.
*   **Mobility:** The presence of a capsule creates a discrete tissue plane, making the tumour palpable, mobile (nonfixed), and easily excisable. 
*   **Exceptions:** Some benign tumours lack a capsule (unencapsulated), such as Haemangioma and uterine Leiomyoma.

#### Microscopic Features
*   **Differentiation:** Highly well-differentiated. The neoplastic cells closely resemble their normal parent tissue counterparts.
*   **Growth Pattern:** Organized and orderly growth. Cellular polarity is maintained.
*   **Cytological Features:** Uniform nuclei, normal cell size and shape, and a low Nuclear-cytoplasmic ratio (N:C ratio). 
*   **Mitotic Figures:** Minimal mitotic activity. If present, mitoses are of normal configuration (no atypical or tripolar spindles).

*Mnemonic to remember the features of a Benign Tumour:*
**CAME**
**C** - **Capsulated** / **Circumscribed**
**A** - **Absent metastasis** (The absolute hallmark)
**M** - **Mobile** / **Mitosis** is low and normal
**E** - **Expansile growth** (Pushes surrounding tissue rather than invading) / **Excellent prognosis**

### Benign vs. Malignant Tumours
The distinction between benign and malignant is the most crucial task in surgical pathology. It dictates patient prognosis and treatment. 

| Feature | Benign Tumour | [[Malignant Tumour]] (Cancer) |
| :--- | :--- | :--- |
| **Differentiation** | Well-differentiated; closely resembles normal tissue. | Ranges from well-differentiated to poorly differentiated or completely undifferentiated ([[Anaplasia]]). |
| **Rate of Growth** | Usually slow-growing. Few, normal mitoses. | Usually rapid-growing. Numerous, atypical mitoses. |
| **Local Invasion** | Cohesive, expansile mass. Usually encapsulated. Pushes normal tissue aside. | Locally invasive and infiltrative. Destroys surrounding normal tissue. Lacks a true capsule. |
| **Metastasis** | **Absent.** Never metastasizes. | Frequently present. This is the absolute hallmark of malignancy. |

> [!warning] Diagram Alert
> Side-by-side comparison drawing of a benign encapsulated fibroadenoma pushing normal breast tissue vs an invasive, irregular, non-encapsulated malignant carcinoma infiltrating normal breast tissue

### Clinical Consequences of Benign Tumours
Although benign tumours do not metastasize and generally have an excellent prognosis, they are not entirely harmless. They can cause significant morbidity and occasionally mortality through several mechanisms:
*   **Mass Effect / Compression:** Depending on the location, expansion can compromise vital structures. For example, a benign [[Pituitary adenoma]] can compress the optic chiasm causing visual field defects, or destroy the normal pituitary gland leading to [[Hypopituitarism]].
*   **Mechanical Obstruction:** Benign tumours in the gastrointestinal tract can obstruct the lumen or act as a lead point for [[Intussusception]].
*   **Hormone Production:** Functional (endocrine) benign tumours can secrete excess hormones causing severe clinical syndromes (e.g., excess insulin from an [[Insulinoma]] causing fatal hypoglycemia).
*   **Bleeding and Infection:** Tumours growing on mucosal surfaces may ulcerate due to trauma or ischemia, leading to haemorrhage or secondary infection.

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
