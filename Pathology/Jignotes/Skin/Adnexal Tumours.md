---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 915
---

# Adnexal Tumours

*Information Disclaimer: The detailed classification and histopathology of adnexal tumours (aside from sebaceous carcinoma and the term calcifying epithelioma of Malherbe) rely on external medical knowledge to provide a complete exam-ready note. You may want to independently verify this information.*

### Classification of Adnexal Tumours
Adnexal tumours (or appendageal tumours) of the skin are a diverse group of neoplasms differentiating toward one or more of the cutaneous appendages. They are broadly classified based on their primary line of differentiation.

| Lineage of Differentiation | Common Benign Neoplasms | Malignant Counterparts |
| :--- | :--- | :--- |
| **Hair Follicle** | [[Pilomatricoma]], [[Trichoepithelioma]], Trichilemmoma | Malignant pilomatricoma |
| **Sebaceous Gland** | Sebaceous adenoma, Sebaceoma | Sebaceous carcinoma |
| **Eccrine Sweat Gland** | [[Syringoma]], Eccrine poroma, [[Adnexal Tumours\|Clear cell hidradenoma]] | Eccrine adenocarcinoma |
| **Apocrine Sweat Gland** | Cylindroma, [[Syringocystadenoma papilliferum]] | Apocrine adenocarcinoma |

---

### Tumours of Hair Follicle Origin

#### 1. Pilomatricoma (Calcifying Epithelioma of Malherbe)
A benign tumour differentiating toward the hair matrix, commonly presenting as a firm, deep-seated subcutaneous nodule on the face, neck, or upper extremities, predominantly in children and young adults.
*   **Microscopy:** 
    *   Composed of irregular islands of epithelial cells.
    *   **Basaloid cells**: Small, intensely basophilic cells located at the periphery of the tumour nests.
    *   **Ghost cells** (or **Shadow cells**): Central, pale, eosinophilic, anucleate cells representing abruptly keratinized hair matrix cells.
    *   **Stromal reaction**: Prominent **foreign body giant cell reaction** and chronic inflammation surrounding the keratinous debris.
    *   Frequent **dystrophic calcification** and occasional ossification.

#### 2. Trichoepithelioma
A benign proliferation differentiating towards the hair follicle.
*   **Clinical:** Presents as solitary or multiple firm papules on the face. Multiple lesions are inherited (autosomal dominant) and associated with **Brooke-Spiegler syndrome**.
*   **Microscopy:**
    *   Nests and cords of uniform **basaloid cells** resembling primitive hair bulbs.
    *   Presence of **horn cysts** (keratin-filled microcysts).
    *   Surrounded by a dense, cellular, and fibrotic **mesenchymal stroma**.

---

### Tumours of Sebaceous Gland Origin

#### 1. Sebaceous Adenoma
A benign tumour with mature sebaceous differentiation.
*   **Clinical:** Presents as a yellow papule or nodule, usually on the head and neck. Highly significant due to its association with **Muir-Torre syndrome** (a variant of [[Lynch Syndrome|Lynch syndrome]] featuring internal malignancies, commonly colonic carcinoma).
*   **Microscopy:** 
    *   Sharply demarcated lobular architecture.
    *   Peripheral rim of dark, germinative **basaloid cells** (comprising <50% of the lobule).
    *   Central transition into mature **sebocytes** showing abundant, pale, bubbly, lipid-laden cytoplasm.

#### 2. Sebaceous Carcinoma
A highly aggressive, malignant adnexal tumour that arises most frequently in the periorbital region (e.g., from the Meibomian glands of the eyelids) but can occur elsewhere.
*   **Microscopy:**
    *   Tumour cells are arranged as irregular lobules with peripheral basaloid cells and pale cells in the centre.
    *   The cells demonstrate sebaceous differentiation appreciated by **foamy, vacuolated cytoplasm** (lipid vesicles).
    *   Marked nuclear pleomorphism, prominent nucleoli, and brisk, atypical mitotic figures.
    *   Can exhibit **pagetoid spread** (intraepithelial upward spread of malignant cells).

---

### Tumours of Eccrine Gland Origin

#### 1. Syringoma
A benign tumour differentiating toward the intraepidermal eccrine duct.
*   **Clinical:** Typically presents as multiple, small (1-2 mm), skin-colored papules symmetrically distributed around the lower eyelids; more common in females.
*   **Microscopy:**
    *   Embedded within a dense, sclerotic **fibrous stroma**.
    *   Numerous small, cystic ducts lined by a double layer of cuboidal epithelial cells.
    *   Characteristic comma-like or **tadpole-shaped epithelial tails** extending from the ducts.

#### 2. Eccrine Poroma
A benign tumour originating from the intraepidermal eccrine duct (acrosyringium).
*   **Clinical:** Solitary, highly vascularized nodule frequently found on the acral surfaces (palms and soles).
*   **Microscopy:**
    *   Broad, anastomosing bands of monotonous, uniform cuboidal cells.
    *   Extends downwards from the epidermis into the underlying dermis.

---

### Tumours of Apocrine Gland Origin

#### 1. Cylindroma
A benign tumour differentiating toward the apocrine gland.
*   **Clinical:** Most common on the scalp and forehead. Multiple, coalescing, dome-shaped nodules can cover the entire scalp, classically termed a **Turban tumour**.
*   **Microscopy:**
    *   Islands of basaloid cells arranged in a mosaic-like or **jigsaw puzzle pattern**.
    *   Nests are intimately surrounded by a thick, highly eosinophilic, hyalinized **basement membrane material**.

#### 2. Syringocystadenoma Papilliferum
A benign apocrine tumour often associated with a pre-existing **nevus sebaceus**.
*   **Microscopy:**
    *   Cystic invaginations extending from the epidermis into the dermis.
    *   Villi-like **papillary projections** lining the cysts, covered by a double layer of epithelium (outer cuboidal and inner tall columnar cells).
    *   The fibrovascular cores of the papillae classically contain a dense **plasma cell infiltrate**.

---

### Exam-Yield Mnemonics

*   **P**ilomatricoma features: **P**ale **P**hantoms (**Ghost cells**) and **P**eripheral basaliomas.
*   **S**yringoma = **S**mall **S**weat ducts shaped like **S**perm (tadpoles), typically seen around the **S**ight (eyes).
*   **C**ylindroma = **C**ranium (scalp location), **C**overed by **C**ollagenous basement membranes in a jigsaw pattern.
*   **M**uir-**T**orre Syndrome = **M**ultiple **T**umours (Sebaceous adenomas + GI malignancies).

> [!warning] Diagram Alert
> Histopathological flowchart outlining the microscopic distinction of adnexal tumours: showing ghost cells in Pilomatricoma, tadpole-shaped ducts in Syringoma, and jigsaw puzzle nests in Cylindroma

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
