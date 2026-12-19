---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 821
---

# Teratoma of Ovary

### Definition and Histogenesis

A teratoma is a specialized type of mixed germ cell tumor derived from totipotent germ cells (specifically, the ovum after its first meiotic division). These cells have the unique capacity to undergo divergent differentiation, giving rise to recognizable mature or immature tissues representative of more than one embryonic germ cell layer: ectoderm, mesoderm, and endoderm. 

In the ovary, teratomas constitute approximately 15-20% of all ovarian tumors and are broadly classified into three categories based on their differentiation and biologic behavior:
1. **Mature (Benign) Teratomas** (e.g., [[Dermoid cyst]])
2. **Immature (Malignant) Teratomas**
3. **Monodermal (Specialized) Teratomas**

> [!warning] Diagram Alert
> schematic representation of ovarian teratoma histogenesis showing derivation from a totipotent germ cell dividing into ectodermal, mesodermal, and endodermal lineages

---

### 1. Mature Cystic Teratoma (Dermoid Cyst)

This is the most common germ cell tumor in females, accounting for over 90% of all ovarian teratomas. It is overwhelmingly benign and frequently affects young women during their reproductive years. Approximately 10% of cases present with bilateral involvement.

#### Gross Morphology
*   **Appearance:** Characteristically presents as a large, unilocular ovarian cyst (10-15 cm in diameter). 
*   **Contents:** The cyst is typically filled with malodorous, paste-like sebaceous secretions admixed with matted masses of [[hair]].
*   **Rokitansky's Protuberance:** A pathognomonic solid prominence or nodule projecting from one area of the cyst wall. This nipple-like structure often harbors a bizarre helter-skelter arrangement of solid tissues such as bone, cartilage, and fully formed teeth. 

#### Microscopic Features
*   **Cyst Wall Lining:** Primarily lined by mature stratified squamous epithelium resembling normal epidermis, complete with underlying cutaneous adnexal structures like [[sebaceous glands]], sweat glands, and hair follicles. 
*   **Tissue Diversity:** Viewing the cyst wall yields a kaleidoscopic pattern of mature tissues from various germ layers:
    *   *Ectodermal:* Skin, adnexa, neural tissue (brain/glia), [[retina]].
    *   *Mesodermal:* Cartilage, bone, adipose tissue, smooth muscle.
    *   *Endodermal:* Respiratory epithelium (bronchus), [[intestinal mucosa]], thyroid tissue, salivary gland.

*Mnemonic for Dermoid Cyst Contents:* **STITCH**
*   **S**ebaceous glands/Skin
*   **T**eeth
*   **I**ntestinal mucosa
*   **T**hyroid tissue
*   **C**artilage
*   **H**air

#### Complications and Clinical Behavior
*   **Torsion:** The unequal weight distribution (due to the dense Rokitansky's protuberance) predisposes the ovary to twisting, leading to acute pelvic pain and infarction.
*   **Rupture:** Spontaneous or traumatic rupture spills the highly irritant sebaceous contents into the peritoneal cavity, causing severe chemical peritonitis.
*   **Malignant Transformation:** Occurs in a very small fraction (~1-2%) of mature teratomas. The most common malignancy to arise is [[squamous cell carcinoma]] derived from the epidermal lining.

---

### 2. Immature Teratoma

An immature teratoma is a rare, malignant variant that predominantly affects prepubertal children and young adults (typically under 18 years of age). 

#### Gross Morphology
*   Presents as a bulky, predominantly solid ovarian mass with a variegated appearance.
*   The cut surface demonstrates areas of fleshy solid tissue, hemorrhage, and [[Tissue Necrosis|necrosis]], interspersed with only small cystic spaces (unlike the entirely cystic mature counterpart).

#### Microscopic Features
*   Composed of incompletely differentiated, primitive tissues resembling embryonic or fetal structures rather than adult organs.
*   **Diagnostic Hallmark:** The presence of primitive neuroepithelium (often forming neuroectodermal rosettes or tubules) is the most critical feature.
*   **Prognosis and Grading:** The biologic behavior, malignant potential, and histological grade depend directly on the proportion and quantity of immature neuroepithelium present in the tumor.

---

### 3. Monodermal (Specialized) Teratoma

These are highly specialized teratomas characterized by the predominant or exclusive overgrowth of a single specific tissue type.

*   **Struma Ovarii:** A teratoma composed entirely or predominantly of mature thyroid tissue. The thyroid follicles are filled with colloid. It can be functionally active and occasionally secrete sufficient thyroid hormones to cause clinical [[Physiology/Jignotes/Thyroid Gland/Hyperthyroidism]].
*   **Ovarian Carcinoid:** Arises from neuroendocrine cells (argentaffin cells) of the intestinal epithelium within a pre-existing teratoma. It can secrete serotonin, bypassing hepatic metabolism and leading directly to [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]] (flushing, diarrhea, bronchospasm) and [[carcinoid heart disease]].

---

### Differentiating Mature vs. Immature Teratoma

| Feature | Mature Teratoma (Dermoid Cyst) | Immature Teratoma |
| :--- | :--- | :--- |
| **Age Group** | Reproductive age group | Children and young adolescents |
| **Biologic Behavior** | Benign (with 1-2% malignant transformation) | Malignant |
| **Gross Architecture** | Unilocular cystic lesion | Bulky, solid with areas of hemorrhage and necrosis |
| **Microscopy** | Fully differentiated, adult-type mature tissues (skin, hair, cartilage) | Primitive/embryonic elements |
| **Diagnostic Marker** | Presence of Rokitansky's protuberance | Presence of immature neuroepithelium |
| **Prognosis** | Excellent; surgical excision is usually curative | Dependent on the grade/quantity of immature neuroepithelium |

> [!warning] Diagram Alert
> microscopic comparison showing well-differentiated squamous epithelium and mature cartilage in mature teratoma vs primitive rosette-forming neuroepithelium in immature teratoma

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
