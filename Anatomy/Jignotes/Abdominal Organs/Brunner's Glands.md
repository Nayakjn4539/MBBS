---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 651
---

# Brunner's Glands

### Brunner's Glands (Duodenal Glands)

**Brunner’s glands** are highly branched, tubuloacinar (or tubuloalveolar) [[mucous glands]] uniquely located in the gastrointestinal tract. They are the hallmark histological feature used to identify the duodenum and distinguish it from the rest of the small intestine.

#### Location and Distribution
*   **Primary Location:** They are found exclusively within the submucosa of the [[duodenum]].
*   **Extent:** They occupy the vast majority of the submucosal layer of the duodenum, being most dense in the proximal portion and gradually decreasing in number towards the duodenojejunal junction.
*   **Absence:** They are notably absent in the jejunum and ileum.

#### Histological Features
*   **Position:** They are situated deep to the muscularis mucosae.
*   **Acini Structure:** The secretory acini are lined by simple cuboidal or low columnar pyramidal cells.
*   **Cellular Appearance:** Under standard H&E staining, the cells present typical mucous-secreting characteristics—a pale, "empty" looking cytoplasm filled with mucinogen granules, and a flattened nucleus that is pushed to the basal portion of the cell.
*   **Duct System:** The excretory ducts of Brunner's glands pierce upward through the muscularis mucosae and empty their secretions directly into the bases of the intestinal glands (crypts of Lieberkühn) or the bases of the villi. 

> [!warning] Diagram Alert
> Histological section of the duodenum showing the mucosa with villi and the submucosa completely occupied by the highly branched Brunner's glands

#### Functions
*   **Acid Neutralization & Protection:** They secrete a thick, alkaline mucus. Because the duodenum receives highly acidic chyme directly from the stomach, this alkaline secretion is crucial for coating and protecting the duodenal mucosal lining from acid-induced damage and ulceration.
*   **Enzyme Secretion:** They secrete human epidermal growth factor (urogastrone). This hormone-like factor has two major roles:
    1.  It stimulates cell division and regeneration of the epithelial cells.
    2.  It acts systematically to inhibit the secretion of hydrochloric acid (HCl) by the parietal cells of the stomach.

#### Distinguishing the Small Intestine
When identifying histological slides of the small intestine, Brunner's glands are the definitive key. 
*   **Duodenum:** Presence of Brunner's glands in the submucosa.
*   **Jejunum:** Lacks both Brunner's glands and Peyer's patches.
*   **Ileum:** Lacks Brunner's glands but contains prominent Peyer's patches (lymphatic nodules) in the lamina propria and submucosa.

#### Summary of Key Characteristics

| Feature | Description |
| :--- | :--- |
| **Gland Type** | Highly branched tubuloacinar/tubuloalveolar |
| **Anatomical Location** | Submucosa of the duodenum |
| **Cellular Lining** | Simple cuboidal/low columnar pyramidal cells |
| **Duct Openings** | Bases of the crypts of Lieberkühn |
| **Primary Secretions** | Alkaline mucus and human epidermal growth factor |

> **Mnemonic to Remember Brunner's Glands:**
> **B**runner's **B**uffers **B**ad acid in the **D**eep **D**uodenum!
> *   **B**runner's = Brunner's glands
> *   **B**uffers **B**ad acid = Secretes alkaline mucus
> *   **D**eep = Located deep in the submucosa
> *   **D**uodenum = Exclusively found in the duodenum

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
