---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 190
---

# Breast - Congenital Abnormalities

### Classification of Congenital Breast Abnormalities

Congenital anomalies of the breast typically arise from defects during embryological development along the mammary ridge. They can be broadly classified into anomalies of number, form, and development.

#### 1. Anomalies of Number

These are defects related to the persistence or failure of development of the milk line.

- **Polythelia (Supernumerary Nipples)**
  - **Definition:** Presence of accessory nipples without underlying glandular breast tissue.
  - **Location:** Found anywhere along the embryonic milk line (mammary ridge), which extends from the axilla to the groin. Rarely, they can be seen on the inner aspect of the thigh.
  - **Clinical Presentation:** Often mistaken for moles (nevi). They are usually asymptomatic but may become pigmented or prominent during puberty or pregnancy.
  - **Significance:** Generally benign, but there is a reported association with renal anomalies in some cases.

- **Polymastia (Accessory Breast Tissue)**
  - **Definition:** Presence of accessory breast tissue (glandular tissue), with or without a nipple/areola.
  - **Location:** Most commonly found in the axilla (often termed the axillary tail of Spence, though true ectopic tissue is separate). Like polythelia, it occurs along the milk line.
  - **Clinical Presentation:**
    - May present as a lump in the axilla or groin.
    - The tissue responds to hormonal changes; it may swell and become tender during [[menstruation]] or pregnancy.
    - **Milk discharge:** Milk may discharge through these accessory nipples during [[Physiology of Lactation|lactation]].
  - **Complications:** This tissue is subject to the same pathologies as normal breast tissue, including [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]], mastitis, and carcinoma.

- **Amastia**
  - **Definition:** Complete absence of breast tissue and nipple.
  - **Etiology:** Rare condition due to the failure of the mammary ridge to develop or complete involution of the ridge.
  - **Association:** Strongly associated with Poland syndrome.

- **Amazia**
  - **Definition:** Absence of breast glandular tissue, but the nipple is present.
  - **Context:** Often iatrogenic (following radiation therapy to the chest wall in childhood) but can be congenital.

---

> [!warning] Diagram Alert
> Drawing of the anterior trunk of a human showing the "Milk Line". A curved line extending from the mid-axilla, running through the normal nipple position, down the abdomen, and ending at the medial groin/upper thigh. Mark "X"s along the line to indicate common sites for Polythelia.

---

#### 2. Anomalies of Form and Development

**Poland Syndrome**
This is a spectrum of disorders characterized by unilateral chest wall hypoplasia.

- **Pathology:**
  - **Amastia** or severe hypoplasia of the breast.
  - **Muscle Defect:** Congenital absence of the sternocostal head of the pectoralis major muscle.
  - **Associated Defects:**
    - Hypoplasia of the subcutaneous tissue.
    - Chest wall deformities (rib defects).
    - Hand anomalies (e.g., syndactyly or brachydactyly) on the ipsilateral side.
- **Clinical Significance:** Primarily cosmetic; requires reconstructive surgery (e.g., latissimus dorsi flap or implants) for symmetry.

**Congenital Nipple Inversion**

- **Presentation:** The nipple lies below the level of the areola.
- **Characteristics:**
  - Usually **bilateral**.
  - Often slit-like or transverse.
  - Can be everted (pulled out) temporarily.
  - **History:** The patient will report the condition has been present since puberty.
- **Differentiation:** It is crucial to differentiate this from **recent nipple retraction**, which is a red flag for [[Breast Carcinoma#Carcinoma of the Breast|carcinoma of the breast]] or chronic inflammation.

| Feature        | Congenital Inversion            | Recent Retraction (Acquired)                        |
| :------------- | :------------------------------ | :-------------------------------------------------- | ---------------------------------------- |
| **Onset**      | Since puberty                   | Recent onset with present illness                   |
| **Laterality** | Usually Bilateral               | Often Unilateral                                    |
| **Mobility**   | Can often be everted            | Fixed / Tethered                                    |
| **Cause**      | Shortened ducts / developmental | Carcinoma, [[Pathology/Jignotes/Breast/Duct Ectasia | Duct Ectasia]], [[chronic inflammation]] |

**Symmastia**

- **Definition:** A condition where the breasts grow together medially, crossing the midline with no distinct intermammary sulcus (cleavage).
- **Etiology:** Can be congenital or a complication of breast augmentation surgery (displacement of implants).

---

### Mnemonic for Poland Syndrome

**P** - **P**ectoralis major missing
**O** - **O**ne side (Unilateral)
**L** - **L**imb anomalies (Syndactyly)
**A** - **A**mastia (Breast absent)
**N** - **N**ipple absent or hypoplastic
**D** - **D**eformity of chest wall (Ribs)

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
