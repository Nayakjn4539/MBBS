---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 658
---

# Jejunum

### Gross Anatomy of the Jejunum

The jejunum is the middle segment of the small intestine, seamlessly continuing from the duodenum at the duodenojejunal flexure and gradually transitioning into the ileum. 

*   **Length:** Approximately 2.5 meters long.
*   **Location:** Primarily occupies the upper and left parts of the abdominal cavity.
*   **Lumen and Walls:** The jejunum is characterized by thicker, more vascular walls, and a wider lumen that is often found empty in cadavers.
*   **Mucosal Folds:** Features large, well-developed, and closely set permanent circular folds (*plicae circulares*) that increase surface area for maximum absorption.

### Blood Supply
*   **Arterial Supply:** Derived from the left side of the [[superior mesenteric artery]] (SMA). Usually, 4 to 6 jejunal branches arise from the proximal portion of the SMA.
*   **Vascular Arcades:** Forms only 1 or 2 tiers of arterial arcades within the mesentery.
*   **Vasa Recta:** The straight arteries (vasa recta) extending from the arcades to the jejunal wall are notably **longer and fewer** compared to those in the ileum.

### Microscopic Anatomy (Histology)
The jejunum exhibits the classic four-layered structure of the gastrointestinal tract, with distinctive distinguishing features.

**1. Mucosa**
*   **Villi:** Features abundant, large, thick, and **tongue-shaped (or leaf-like)** mucosal projections. 
*   **Epithelium:** Lined by a [[simple columnar epithelium]] with a prominent brush border (microvilli) to facilitate absorption. Goblet cells are interspersed among the columnar cells and are more numerous here than in the duodenum.
*   **Lamina Propria:** Contains simple tubular intestinal glands (crypts of Lieberkühn) lined by columnar cells, goblet cells, Paneth cells, and enteroendocrine cells. It also contains lymphatic cells, macrophages, and smooth muscle cells.
*   **Muscularis Mucosae:** Consists of inner circular and outer longitudinal smooth muscle fibers.

**2. Submucosa**
*   Composed of loose connective tissue containing blood vessels, lymphatics, and the submucosal (Meissner’s) nerve plexus.
*   **Key Identification Feature:** Absolutely **lacks** Brunner’s glands (which are restricted to the duodenum) and lacks Peyer's patches (which are prominent in the ileum).

**3. Muscularis Externa**
*   Comprises an inner circular and an outer longitudinal layer of smooth muscle.
*   The myenteric (Auerbach’s) nerve plexus is situated between these two muscle layers to control peristalsis.

**4. Serosa**
*   The jejunum is completely enclosed by visceral peritoneum (serosa) consisting of a single layer of mesothelial cells over connective tissue.

> [!warning] Diagram Alert
> Transverse section of the jejunum showing tall tongue shaped villi and a submucosa devoid of any glands or large lymphoid aggregates

### Comparison: Jejunum vs. Ileum
Differentiating the jejunum from the ileum is a highly tested concept in anatomical and surgical studies. 

| Feature | Jejunum | Ileum |
| :--- | :--- | :--- |
| **Location** | Upper and left parts of the intestinal area | Lower and right parts of the intestinal area |
| **Wall Thickness** | Thicker and more vascular | Thinner and less vascular |
| **Lumen** | Wider and often empty | Narrower and often loaded |
| **Mesentery Fat** | Less abundant (translucent "windows" present) | More abundant (no windows) |
| **Arterial Arcades** | Fewer (1 or 2 tiers) | More numerous (3 to 6 tiers) |
| **Vasa Recta** | Longer and fewer | Shorter and more numerous |
| **Mucosal Folds (Plicae)** | Larger and more closely set | Smaller and sparse |
| **Villi Shape** | Large, thick, tongue or leaf-like | Shorter, thinner, finger-like |
| **Lymphatic Tissue**| Solitary follicles are fewer; **No Peyer's patches** | Solitary follicles are numerous; **Peyer's patches present** |

**Mnemonic to remember Jejunal characteristics:**
Remember the **4 L's** of the Jejunum:
*   **L**eft and upper quadrant location.
*   **L**arge, leaf-like villi.
*   **L**ong vasa recta.
*   **L**ess fat in the mesentery (creating translucent windows).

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
