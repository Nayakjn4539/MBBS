---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 121
---

# Jejunum Histology

### Histological Layers of the Jejunum

The [[jejunum]] represents the middle segment of the small intestine, extending approximately 2.5 meters in length and connecting the [[duodenum]] to the [[ileum]]. Its histological architecture is optimized for nutrient absorption and follows the classic four-layered structure of the gastrointestinal tract.

#### 1. Mucosa
The innermost layer is highly specialized to increase the surface area for absorption. It features permanent circular folds called plicae circulares (valves of Kerckring), which are larger, more closely set, and more prominent in the jejunum than in other intestinal segments. 
*   **Lining Epithelium:** Composed of [[simple columnar epithelium]] characterized by a brush border made of numerous [[microvilli]]. 
*   **[[Goblet cells]]:** These mucus-secreting unicellular glands are interspersed between the columnar cells. They are more numerous in the jejunum than in the duodenum.
*   **[[Villi]]:** The mucosal projections in the jejunum are typically tongue-shaped (or leaf-like). They are shorter, narrower, and fewer compared to the duodenum, but larger and thicker than those in the ileum. The core of each villus is formed by the lamina propria.
*   **Lamina Propria:** A loose connective tissue layer containing lymphatic cells, [[macrophages]], smooth muscle cells, and blood vessels. It houses the intestinal glands known as the [[crypts of Lieberkühn]], which extend down to the muscularis mucosae.
*   **Muscularis Mucosae:** A thin band of smooth muscle separating the mucosa from the submucosa, consisting of inner circular and outer longitudinal layers.

> [!warning] Diagram Alert
> A cross-sectional diagram of the jejunum wall illustrating the tongue-shaped villi, crypts of Lieberkühn, and the prominent plicae circulares extending into the lumen

#### 2. Submucosa
*   Composed of dense irregular connective tissue containing blood vessels and lymphatics.
*   Houses the submucosal nerve plexus, also known as Meissner's plexus.
*   **Key Identification Feature:** The jejunal submucosa strictly lacks both [[Brunner's glands]] (found in the duodenum) and Peyer's patches (found in the ileum). 

#### 3. Muscularis Externa
*   Composed of two distinct smooth muscle layers: an inner circular layer and an outer longitudinal layer.
*   The myenteric plexus (Auerbach's plexus) is located between these two smooth muscle layers and is responsible for regulating intestinal motility.

#### 4. Serosa
*   The outermost layer of the jejunum is entirely covered by the visceral peritoneum (serosa).

---

### Cellular Composition of the Intestinal Glands
The crypts of Lieberkühn in the jejunum contain several highly specialized cells critical for digestion and immunity:
*   **Enterocytes (Absorptive cells):** Tall columnar cells responsible for the absorption of nutrients.
*   **Goblet cells:** Produce and secrete mucus to lubricate the intestinal lining.
*   **Paneth cells (Zymogen cells):** Located at the base of the crypts, these cells secrete anti-bacterial enzymes such as lysozyme to maintain innate immunity.
*   **Enteroendocrine cells (Enterochromaffin cells):** Associated with endocrine functions, releasing local hormones that regulate gastrointestinal activity.
*   **Stem cells:** Undifferentiated cells that continuously divide to replenish the intestinal epithelium.

---

### Comparison: Jejunum vs. Ileum 

Distinguishing the jejunum from the rest of the small intestine is a high-yield examination topic. 

| Feature | Jejunum | Ileum |
| :--- | :--- | :--- |
| **Location** | Occupies upper and left parts of the intestinal area | Occupies lower and right parts of the intestinal area |
| **Wall Thickness** | Thicker and more vascular | Thinner and less vascular |
| **Lumen** | Wider and often empty | Narrower and often loaded |
| **Plicae Circulares** | Larger and more closely set | Smaller and sparse |
| **Villi Shape** | Tongue-shaped (large, thick, more abundant) | Finger-shaped (shorter, thinner, less abundant) |
| **Peyer's Patches** | Absent | Present (prominent in lamina propria) |
| **Mesenteric Fat** | Less abundant (translucent "windows" present) | More abundant (no "windows") |
| **Arterial Arcades** | 1 or 2 simple arcades | 3 to 6 complex arcades |
| **Vasa Recta** | Longer and fewer | Shorter and more numerous |

---
**Mnemonic for Small Intestine Histology Identification:**
To remember what is missing in the Jejunum's submucosa compared to the rest of the small intestine, use the mnemonic **"Jejunum is Bare in the Middle"**:
*   **B**are = No **B**runner’s glands (which are uniquely in the duodenum).
*   **M**iddle = No **M**assive lymphoid aggregates/Peyer's patches (which are uniquely in the ileum).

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
