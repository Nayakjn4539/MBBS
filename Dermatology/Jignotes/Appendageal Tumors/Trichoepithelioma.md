---
status: pending
tags: []
subject: Dermatology
topic: Appendageal Tumors
up: 261
---

# Trichoepithelioma

Trichoepithelioma is a benign cutaneous adnexal neoplasm that demonstrates differentiation toward the hair follicle. It commonly presents as a small, skin-colored, dome-shaped papule on the face and can occur either sporadically or as part of a genetic syndrome.

#### Clinical Variants
Broadly, the disease is divided into three major clinical presentations:

1. **Solitary Trichoepithelioma**
   * Usually occurs sporadically in adults.
   * Presents as a single, flesh-colored to slightly translucent papule or nodule.
   * **Common locations:** Face (especially the nose, cheeks, and upper lip).
   * Often clinically misdiagnosed as [[Basal cell carcinoma]].

2. **Multiple Familial Trichoepithelioma**
   * An autosomal dominant condition.
   * Onset typically occurs in childhood or puberty.
   * Presents as numerous (often hundreds), symmetrical, small, smooth, dome-shaped, translucent or skin-colored papules.
   * **Locations:** Predominantly concentrated on the central face, particularly the nasolabial folds, nose, and forehead.

3. **Desmoplastic Trichoepithelioma**
   * Presents as an asymptomatic, firm, annular or depressed sclerotic plaque.
   * Often features a raised, rolled border.
   * **Common locations:** Chin and cheeks of young to middle-aged women.
   * It closely mimics the appearance of morpheaform basal cell carcinoma and [[microcystic adnexal carcinoma]].

#### Syndromic Associations
Multiple trichoepitheliomas are a hallmark of **Brooke-Spiegler syndrome**, an autosomal dominant disorder.
* **Genetics:** Caused by germline mutations in the **CYLD gene**, which functions as a tumor suppressor gene involved in deubiquitinating proteins.
* **Clinical Triad:** Patients develop multiple trichoepitheliomas, cylindromas, and spiradenomas.
* **Complications:** Patients with this syndrome are at a heightened risk for the malignant degeneration of their tumors into carcinomas.

> **Mnemonic for Brooke-Spiegler syndrome Tumors:**
> **C**an **S**omeone **T**reat **B**rooke?
> **C**ylindromas
> **S**piradenomas
> **T**richoepitheliomas
> **B**rooke-Spiegler

#### Histopathology
The histopathological diagnosis is critical to distinguish this benign entity from malignant mimickers.
* **Architecture:** Characterized by well-circumscribed nests, cords, and islands of uniform basaloid cells situated in the dermis.
* **Key Features:**
  * **Horn cysts:** Keratin-filled cystic spaces formed by the abrupt keratinization of the basaloid cells.
  * **Papillary mesenchymal bodies:** Specialized fibroblastic stroma that invaginates into the epithelial cell nests, highly resembling the normal hair papilla. 
  * The surrounding stroma is typically dense and fibrotic.
  * Unlike basal cell carcinoma, there is no significant cellular atypia, high mitotic rate, or stromal retraction (clefting) around the tumor islands.

> [!warning] Diagram Alert
> Histological slide comparing Trichoepithelioma (showing horn cysts and papillary mesenchymal bodies) with Basal Cell Carcinoma (showing peripheral palisading and stromal clefting)

#### Differential Diagnosis
The clinical and histological differentiation is heavily tested in board examinations.

| Feature | Trichoepithelioma | Basal cell carcinoma (BCC) | Microcystic adnexal carcinoma (MAC) |
| :--- | :--- | :--- | :--- |
| **Clinical Presentation** | Often multiple, symmetric, flesh-colored/translucent papules | Solitary, pearly, telangiectatic, often ulcerates (rodent ulcer) | Solitary, indurated plaque, often on the upper lip |
| **Histology: Stroma** | Dense, highly organized fibrotic stroma | Myxoid/mucin-rich stroma with retraction artifact (clefting) | Dense sclerotic stroma deeply infiltrating the dermis and muscle |
| **Papillary mesenchymal bodies**| Present | Absent | Absent |
| **Perineural invasion** | Absent | Rare/Occasional | Very common and extensive |
| **Biological Behavior** | Benign, recurrent if incompletely excised | Locally invasive, destructive | Highly infiltrative, locally aggressive |

#### Treatment and Management
Treatment depends heavily on the number of lesions and their cosmetic impact.

* **Solitary Lesions:** 
  * Surgical excision is curative and provides a definitive histopathological diagnosis to rule out Basal cell carcinoma.
* **Multiple Lesions (e.g., Brooke-Spiegler syndrome):**
  * Complete surgical excision is impractical due to the sheer number of tumors.
  * **Destructive modalities:** Dermabrasion, [[electrosurgery]], or resurfacing with a carbon dioxide laser or Er:YAG laser.
  * *Note:* These lesions extend into the dermis. Removing only the superficial portion will result in recurrence, while deeper removal carries a risk of scarring. Treatments must be repeated at regular intervals as new or recurring lesions develop.
  * **Monitoring:** Regular clinical follow-up is necessary to monitor for any rapidly growing or changing lesions that may indicate malignant transformation.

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
