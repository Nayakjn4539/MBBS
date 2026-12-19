---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 130
---

# Pancreas Histology

### General Architecture of the Pancreas

The [[pancreas]] is a highly lobulated, mixed glandular organ possessing both exocrine (approximately 98%) and endocrine (1-2%) functions.

- **Capsule and Septa:** The gland is enveloped by a thin, delicate capsule composed of [[loose connective tissue]]. This capsule extends inwards to form connective tissue septa, which divide the pancreatic parenchyma into distinct pancreatic lobules.
- **Stroma:** The supporting stroma contains [[blood vessels]], lymphatic vessels, nerve fibers, and varying amounts of [[adipose tissue]] (which increases with age).

### Exocrine Pancreas

The exocrine portion is classified histologically as a **compound tubuloacinar (tubuloalveolar) serous gland**.

#### Pancreatic Acini

- **Structure:** Composed of spherical or ovoid clusters of pyramidal cells resting on a basal lamina with a very narrow central lumen.
- **Staining Characteristics:**
  - **Basal Basophilia:** The basal aspect of the cells contains spherical nuclei and abundant rough endoplasmic reticulum (rER) necessary for heavy protein synthesis, which strongly attracts hematoxylin (blue/purple).
  - **Apical Eosinophilia:** The apical aspect contains Golgi complexes and numerous eosinophilic (pink) secretory vesicles.
- **Zymogen Granules:** These are the apically located secretory vesicles that contain inactive precursors of digestive enzymes (trypsinogen, chymotrypsinogen, amylase, [[lipase]], and nucleases). They are released into the duct system via exocytosis.

#### Centroacinar Cells

- **Unique Identifying Feature:** The pancreas uniquely features pale-staining, flattened or squamous-like cells located directly in the center of the pancreatic acinus.
- **Origin:** They represent the intra-acinar origin (the very beginning) of the intercalated ducts invaginating into the acinus.
- **Function:** Stimulated by [[secretin]] to secrete a watery, bicarbonate-rich fluid that neutralizes the highly acidic gastric chyme entering the duodenum.

> [!warning] Diagram Alert
> cross section of a pancreatic serous acinus demonstrating prominent basal basophilia, apical eosinophilia containing zymogen granules, and pale squamous centroacinar cells located within the central lumen

#### Duct System

1.  **Intercalated Ducts**: Begin at the centroacinar cells and are lined by [[simple squamous epithelium]] to low cuboidal epithelium.
2.  **Interlobular Ducts**: Formed by the union of intercalated ducts. They run within the connective tissue septa and are lined by [[simple columnar epithelium]].
3.  **Main Pancreatic Duct** (of Wirsung) and **Accessory Pancreatic Duct** (of Santorini): Lined by tall simple columnar epithelium.

- _Key difference:_ There are **no striated ducts** in the pancreas.

### Endocrine Pancreas

The endocrine compartment consists of highly vascularized, scattered cellular clusters known as the [[Islets of Langerhans]].

- **Location:** Distributed irregularly throughout the exocrine parenchyma, but are most numerous in the tail of the pancreas.
- **Histology:** Under standard H&E staining, the islets appear as rounded, pale-staining islands of polygonal cells standing out against the darkly staining serous acini.
- **Vasculature:** They are thoroughly permeated by a rich network of fenestrated capillaries allowing for rapid hormone release directly into the bloodstream.
- **Cell Types:** Standard H&E cannot differentiate the cell types. Identification requires special techniques like Mallory-Azan staining or [[immunohistochemistry]].

| Cell Type           | Alternate Name | Location in Islet | Secretion                               | Percentage | Staining Characteristics (Mallory-Azan) |
| ------------------- | -------------- | ----------------- | --------------------------------------- | ---------- | --------------------------------------- |
| **[[Alpha cells]]** | A cells        | Periphery         | [[Glucagon]]                            | 15-20%     | Bright red                              |
| **[[Beta cells]]**  | B cells        | Center            | [[Insulin]]                             | 60-70%     | Brownish-orange                         |
| **[[Delta cells]]** | D cells        | Periphery         | [[Somatostatin]]                        | 5-10%      | Blue                                    |
| **PP cells**    | F cells        | Scattered         | [[Pancreatic polypeptide]]              | Rare       | -                                       |
| **D1 cells**    | -              | Scattered         | [[Vasoactive intestinal peptide]] (VIP) | Rare       | -                                       |

> [!warning] Diagram Alert
> histology of the Islets of Langerhans highlighting peripheral alpha cells and central beta cells surrounded by a dense network of fenestrated capillaries

### Differential Diagnosis: Pancreas vs. Parotid Gland

Because both the pancreas and the [[parotid gland]] consist of purely serous acini, they can be easily confused under a microscope.

| Histological Feature         | Pancreas | Parotid Gland                   |
| ---------------------------- | ------------ | ----------------------------------- |
| **Islets of Langerhans** | Present      | Absent                              |
| **Centroacinar cells**   | Present      | Absent                              |
| **Striated ducts**       | Absent       | Present (prominent and easily seen) |
| **Myoepithelial cells**  | Absent       | Present (surrounding acini)         |

_Mnemonic:_
To remember the unique features that distinguish the **P**ancreas from the **P**arotid:
**P-I-C-S**
**P**ancreas has **I**slets and **C**entroacinar cells, but skips the **S**triated ducts!

### Clinical Anatomy & Pathological Correlations

- **[[Acute Pancreatitis]]**: A life-threatening condition caused by the premature, intra-pancreatic activation of proteolytic pancreatic enzymes (often triggered by gallstone obstruction at the hepatopancreatic ampulla or severe alcohol abuse). This leads to severe inflammation, edema, and autodigestion (necrosis) of the pancreatic parenchyma. Clinically confirmed by elevated serum amylase and serum lipase.
- **[[Diabetes Mellitus]]**:
  - _Type 1_: Involves autoimmune destruction of the Beta cells within the Islets of Langerhans, leading to an absolute insulin deficiency.
  - _Type 2_: Characterized by peripheral insulin resistance coupled with a progressive dysfunction of the Beta cells.
- **[[Pancreatic Carcinoma]]**: Most commonly an [[adenocarcinoma]] arising from the ductal epithelium, frequently located in the head of the pancreas. Because of its location, the tumor often compresses the common bile duct, presenting clinically as painless obstructive jaundice.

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
