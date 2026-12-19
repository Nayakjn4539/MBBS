---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 120
---
# Duodenum Histology

The [[duodenum]] is the shortest, widest, and most fixed proximal segment of the small intestine, measuring approximately 25 cm (10 inches) in length. It receives highly acidic chyme from the stomach, alongside alkaline [[bile]] and [[pancreatic juice]]. 

> [!warning] Diagram Alert
> Transverse section of duodenum showing the four histological layers with prominent Brunner's glands in the submucosa and leaf-like villi

#### 1. Mucosa
The innermost layer of the duodenum is highly specialized for absorption and protection against acidic gastric contents. It exhibits three key modifications to increase surface area: plicae circulares (submucosal folds), [[villi]], and [[microvilli]].

*   **Epithelium:** Lined by a [[simple columnar epithelium]] interspersed with mucus-secreting [[goblet cells]]. The luminal surface of the columnar cells features a dense array of microvilli, creating a distinct **striated border** (brush border).
*   **Villi:** In the duodenum, the villi are characteristically broad, tall, and **leaf-like**. The core of each villus is an extension of the lamina propria containing fenestrated capillaries, blind-ended lymphatic vessels called lacteals, and sparse smooth muscle cells.
*   **Lamina Propria:** A layer of loose connective tissue that houses the [[crypts of Lieberkühn]] (intestinal glands). These are short, simple tubular glands formed by invaginations of the epithelium. The cellular composition includes:
    *   **Absorptive columnar cells:** For nutrient uptake.
    *   **Goblet cells:** For mucus secretion (fewer in number here compared to the ileum).
    *   **Paneth cells:** Located at the base of the crypts, containing intensely acidophilic apical granules. They secrete antibacterial substances like lysozyme and alpha-defensins to regulate normal bacterial flora.
    *   **Enteroendocrine cells:** Secrete hormones; notably, G cells secrete gastrin.
    *   **Stem cells:** Located near the base to continuously regenerate the epithelial lining.
*   **Muscularis Mucosae:** A thin layer of [[smooth muscle]] consisting of an inner circular and outer longitudinal layer. Extensions of these muscle fibers project into the villi cores, aiding in their rhythmic movement to pump lymph out of the lacteals.

#### 2. Submucosa
The submucosa is composed of dense irregular connective tissue, housing blood vessels, lymphatics, and the Meissner's plexus (submucosal nerve plexus). 
*   **[[Brunner's glands]] (Duodenal Glands):** This is the **hallmark identification feature** of the duodenum. These are highly branched, tubuloacinar mucous glands situated deep to the muscularis mucosae.
    *   *Function:* They secrete a highly alkaline mucus (rich in bicarbonate) to neutralize the acidic chyme entering from the stomach, thereby protecting the duodenal mucosa and providing an optimal pH for pancreatic enzymes.
    *   *Growth Factors:* They also secrete human epidermal growth factor (urogastrone), which promotes epithelial cell division and inhibits gastric HCl secretion.
    *   *Ducts:* The ducts of Brunner's glands pierce the muscularis mucosae to empty their secretions into the bases of the crypts of Lieberkühn.

#### 3. Muscularis Externa
Responsible for peristalsis and segmentation contractions.
*   **Inner Circular Layer:** A tight, spiraling layer of smooth muscle fibers.
*   **Outer Longitudinal Layer:** A looser, longitudinally arranged layer of smooth muscle fibers.
*   **Myenteric plexus (Auerbach's plexus):** A network of parasympathetic ganglia and nerve fibers located precisely between the inner circular and outer longitudinal muscle layers, controlling gastrointestinal motility.

#### 4. Serosa and Adventitia
*   **Adventitia:** Because the majority of the duodenum is a retroperitoneal organ, its outermost layer is predominantly an adventitia composed of loose connective tissue that blends with surrounding retroperitoneal structures.
*   **Serosa:** Only the initial 2.5 cm (first part) of the duodenum is intraperitoneal and thus covered by a serosa (visceral peritoneum lined by simple squamous mesothelium).

---

### Distinctive Features of the Duodenum (Compared to other Small Intestine segments)

| Feature | Duodenum | Jejunum | Ileum |
| :--- | :--- | :--- | :--- |
| **Villi Shape** | Broad, leaf-like | Tongue-shaped | Short, thin, finger-like |
| **Submucosal Glands** | **Present** (Brunner's glands) | Absent | Absent |
| **Lymphoid Tissue** | Occasional isolated nodules | Occasional isolated nodules | Abundant aggregated nodules (Peyer's patches) |
| **Goblet Cells** | Fewest | Intermediate | Most abundant |

---

### Clinical Anatomy
*   **[[Peptic ulcer disease]]:** The first part of the duodenum is the most common site for peptic ulcers due to direct exposure to highly acidic gastric contents before neutralization by Brunner's glands and pancreatic bicarbonate occurs. Anterior ulcers may perforate into the peritoneal cavity causing [[peritonitis]], while posterior ulcers may erode the gastroduodenal artery causing severe hemorrhage.
*   **Duodenal Cap:** On a barium meal radiograph, the initial segment of the first part of the duodenum appears as a smooth triangular shadow called the duodenal cap because it lacks the prominent plicae circulares seen in the rest of the organ.

---
**Mnemonic to remember the layers of the Duodenum and its key feature:**
**"M.S.M.S. brings Big Bicarbonate"**
*   **M**ucosa
*   **S**ubmucosa ➔ Houses **B**runner's glands (which bring **B**ig **B**icarbonate)
*   **M**uscularis Externa
*   **S**erosa/Adventitia

---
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
