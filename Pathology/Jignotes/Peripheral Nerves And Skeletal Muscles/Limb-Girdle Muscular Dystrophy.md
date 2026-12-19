---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1010
---

# Limb-Girdle Muscular Dystrophy

### Overview and Inheritance
Limb-Girdle Muscular Dystrophy is one of the six major forms of [[muscular dystrophy]], which represents a group of inherited, progressive primary muscle diseases. 
* **Inheritance Pattern:** It primarily exhibits an autosomal recessive inheritance pattern.
* **Age of Onset:** The condition characteristically manifests in childhood or early adulthood.
* **Clinical Context:** A family history of neuromuscular disease is frequently elicited during the clinical evaluation of these patients. 

### Clinical Features
Patients suffering from Limb-Girdle Muscular Dystrophy typically present with the following:
* Insidious onset of unremitting muscular weakness.
* The weakness and [[Kwashiorkor|muscle wasting]] predominantly affect the proximal musculature, specifically targeting the shoulder girdle and pelvic girdle.

### Morphologic Features
The histopathological findings of Limb-Girdle Muscular Dystrophy are shared across the spectrum of all [[muscular dystrophies]]. A muscle biopsy will characteristically demonstrate the following sequential and concurrent changes:
1. **Necrosis:** Widespread muscle fibre necrosis.
2. **Repair:** Evidence of regenerative activity as the body attempts to repair the damaged muscle fibres.
3. **Replacement:** As the disease progresses, the lost skeletal muscle is permanently replaced by interstitial fibrosis and adipose tissue (fatty infiltration).

> [!warning] Diagram Alert
> microscopic features of muscular dystrophy showing muscle fibre necrosis regeneration and replacement by interstitial fibrosis and adipose tissue

### Classification of Major Muscular Dystrophies
To place Limb-Girdle Muscular Dystrophy into the proper pathological context, it is compared with other major forms of muscular dystrophy based on their inheritance patterns:

| Type of Muscular Dystrophy | Inheritance Pattern |
| :--- | :--- |
| **Duchenne Muscular Dystrophy** | X-linked inheritance |
| **Becker Muscular Dystrophy** | X-linked inheritance |
| **Limb-Girdle Muscular Dystrophy** | Autosomal recessive inheritance |
| **Facio-scapulohumeral Dystrophy** | Autosomal dominant inheritance |
| **Oculopharyngeal Dystrophy** | Autosomal dominant inheritance |

### Mnemonic for Limb-Girdle Muscular Dystrophy
To easily recall the key features of the disease, remember the word **GIRDLE**:
* **G**enetics: Autosomal recessive inheritance
* **I**nterstitial fibrosis and adipose tissue replacement
* **R**egenerative activity alongside muscle fibre necrosis
* **D**istribution: Weakness in the shoulder girdle and pelvic girdle
* **L**oss of muscle bulk (progressive wasting)
* **E**arly adulthood or childhood onset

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
