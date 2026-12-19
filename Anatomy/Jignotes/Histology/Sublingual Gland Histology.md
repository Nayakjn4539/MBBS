---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 106
---

# Sublingual Gland Histology

### General Features of the Sublingual Gland
* **Size and Shape:** The [[sublingual gland]] is an almond-shaped structure and is the smallest of the three major [[salivary glands]], weighing approximately 3 to 4 grams.
* **Location:** It is situated in the sublingual fossa of the mandible, lying above the [[mylohyoid muscle]] and directly beneath the mucous membrane of the floor of the mouth. 
* **Contribution:** It contributes only about 10% of the total salivary volume.
* **Nature of Secretion:** It is a mixed gland but is predominantly a **mucous-secreting gland**. 

### Stroma and Capsule
* **Capsule:** Unlike the [[parotid gland]] and [[submandibular gland]], the sublingual gland is **not** surrounded by a well-defined connective tissue capsule. It is also not enclosed by the investing layer of deep cervical fascia.
* **Septa:** It possesses abundant interlobular connective tissue septa that divide the glandular tissue into small lobules.
* **Contents of Septa:** These connective tissue septa house arterioles, venules, nerve fibers, interlobular excretory ducts, and scattered oval-shaped [[adipose tissue]] cells.

> [!warning] Diagram Alert
> histological section of the sublingual gland showing predominantly mucous acini, rare serous demilunes, and the absence of well-defined intercalated and striated ducts

### Parenchyma (Secretory Acini)
The secretory portion of the sublingual gland is primarily tubuloacinar in architecture. 

* **Predominance:** The parenchyma consists almost entirely of mucous acini and mucous tubules. Pure serous acini are extremely rare.
* **Mucous Cells:** 
  * The cells lining the mucous acini are pyramidal or columnar.
  * Their cytoplasm is filled with mucinogen granules, which are washed out during routine tissue processing (H&E staining), giving the cytoplasm a characteristic "empty" or "foamy" appearance.
  * The nuclei are flat, densely stained, and pushed to the extreme basal portion of the cell.
* **Serous Demilunes (Demilunes of Giannuzzi):** 
  * The few serous cells present in the gland are typically found capping the blind ends of the mucous acini in a crescent shape, known as serous demilunes.
  * These cells secrete their watery, enzyme-rich fluid into the acinar lumen through tiny intercellular canaliculi.
* **Myoepithelial Cells:** Contractile myoepithelial cells (basket cells) surround the individual mucous acini and serous demilunes, situated between the basal lamina and the secretory cells. Their contraction facilitates the expulsion of thick, viscous saliva.

### Duct System
The ductal system of the sublingual gland is less highly developed compared to the other major salivary glands.

1. **Intercalated Ducts:** These are very short or completely absent. 
2. **Striated Ducts:** These are extremely rare or absent. The characteristic basal striations (mitochondria aligned in basal infoldings) are generally not a prominent feature here.
3. **Intralobular Ducts & Interlobular Ducts:** Nonstriated intralobular excretory ducts and interlobular ducts are highly prevalent and lined by simple cuboidal to columnar epithelium.
4. **Excretory Ducts:** Instead of forming a single large duct, the gland drains via 10 to 12 small ducts (Ducts of Rivinus) that open directly onto the crest of the sublingual fold in the floor of the mouth.

### Innervation and Embryology
* **Embryology:** The gland develops during the 8th week of intrauterine life from endodermal epithelial buds in the sulcus surrounding the sublingual folds on the floor of the mouth.
* **Parasympathetic Innervation:** Secretomotor fibers are derived from the [[Facial nerve]] (VII). Preganglionic fibers travel via the [[chorda tympani nerve]] and synapse in the [[submandibular ganglion]]. Postganglionic fibers directly innervate the gland to stimulate mucous secretion.

### Applied Histology
* **Ranula:** A localized, thin-walled, bluish cystic swelling in the floor of the mouth (underneath the tongue). It occurs when the ducts of the sublingual gland are traumatized or obstructed, leading to a massive retention cyst (mucus extravasation). A "plunging ranula" can even extend through the mylohyoid muscle into the neck.
* **Sublingual Drug Administration:** The floor of the mouth is lined by non-keratinized stratified squamous epithelium with a highly vascular underlying lamina propria. Because the sublingual gland secretions keep this area moist, medications (like sublingual nitroglycerin) are rapidly absorbed directly into the systemic circulation, bypassing first-pass liver metabolism.

### Histological Comparison of Major Salivary Glands

| Feature | Parotid Gland | Submandibular Gland | Sublingual Gland |
| :--- | :--- | :--- | :--- |
| **Secretory Acini** | Purely serous acini | Mixed (predominantly serous acini) | Mixed (predominantly mucous acini) |
| **H&E Appearance** | Darkly basophilic (serous) | Mostly basophilic with some pale mucous cells | Mostly pale, empty/foamy (mucous) |
| **Serous Demilunes** | Absent | Present | Present (capping the mucous tubules) |
| **Intercalated Ducts** | Long and prominent | Short | Short or absent |
| **Striated Ducts** | Prominent | Long and prominent | Very rare or absent |
| **Capsule** | Thick, well-defined | Well-defined | Ill-defined / Absent |

**Mnemonic:** 
To remember the primary secretion type of the sublingual gland, remember: 
**SubL**ingual = **S**o **L**oaded with **M**ucus (Mostly Mucous).
Its duct system is also **S**hort & **L**acking (lacks prominent intercalated and striated ducts).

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
