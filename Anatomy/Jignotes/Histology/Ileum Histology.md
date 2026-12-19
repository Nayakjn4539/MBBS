---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 122
---

# Ileum Histology

### General Organization of the Ileum

The [[ileum]] is the distal and longest segment of the small intestine, measuring approximately 3.5 meters in length, and it terminates at the ileocecal junction. Functionally, it is responsible for the absorption of nutrients, specifically [[vitamin B12]] and [[bile salts]], as well as serving as a major site for mucosal immunity. Histologically, the wall of the ileum follows the general structural plan of the gastrointestinal tract and is composed of four distinct layers: mucosa, submucosa, muscularis externa, and serosa.

### Layer-by-Layer Histological Description

#### 1. Mucosa
The innermost layer of the ileum is highly specialized for absorption and immune defense. It consists of three sub-layers:

*   **Lining Epithelium**: 
    *   The mucosal surface is lined by a [[simple columnar epithelium]] equipped with a highly developed striated border of [[microvilli]] to maximize absorptive surface area.
    *   **[[Goblet cells]]** are scattered throughout the epithelium. These unicellular mucous glands increase in number progressively from the [[duodenum]] to the terminal ileum.
    *   **M-cells** (Microfold cells) are specialized epithelial cells that specifically overlay the Peyer's patches. They lack typical microvilli and function as antigen-transporting cells, capturing bacterial antigens from the gut lumen and delivering them to the underlying [[lymphocytes]].
*   **Lamina Propria**:
    *   This loose connective tissue layer forms the core of the [[villi]] and houses the intestinal glands (also known as the [[crypts of Lieberkühn]]). 
    *   **Peyer's patches**: The most defining histological characteristic of the ileum. These are large, organized aggregations of lymphatic nodules located predominantly along the antimesenteric border of the intestinal wall. There are roughly 100 of these patches in the human ileum. They contain a high density of [[B-lymphocytes]], [[T-lymphocytes]], [[macrophages]], and [[dendritic cells]] which aid in destroying pathogenic microorganisms. The follicles often merge with indistinct boundaries and extend deeply into the underlying layers.
*   **Muscularis Mucosae**: 
    *   A thin band of smooth muscle normally separating the mucosa from the submucosa. In the ileum, the massive Peyer's patches frequently disrupt and break through the muscularis mucosae to invade the underlying submucosa.

#### 2. Surface Modifications of the Mucosa
*   **Plicae Circulares** (Valves of Kerckring): These are permanent, transverse folds containing a core of submucosa. In the ileum, they are sparse, less prominent than in the jejunum, and may be entirely absent in the terminal portion.
*   **Villi**: The mucosal projections in the ileum are distinctively few, short, thin, and finger-like (slender). Each villus contains a central blind-ending lymphatic capillary known as a lacteal.

> [!warning] Diagram Alert
> Histological transverse section of the ileum highlighting thin finger-like villi, simple columnar epithelium with abundant goblet cells, crypts of Lieberkuhn, and prominent Peyer's patches breaking through the muscularis mucosae into the submucosa

#### 3. Submucosa
*   Formed by [[dense irregular connective tissue]].
*   It houses large [[blood vessels]], lymphatic vessels, and the parasympathetic submucosal nerve plexus (Meissner's plexus).
*   It contains the deep extensions of the Peyer's patches originating from the lamina propria. 
*   *Crucial identification feature*: [[Brunner's glands]] are completely absent in the ileum.

#### 4. Muscularis Externa
*   Composed of two distinct layers of smooth muscle: an **inner circular layer** and an **outer longitudinal layer**.
*   Between these two muscle layers lies the myenteric nerve plexus (Auerbach's plexus), which coordinates gastrointestinal motility and peristalsis.

#### 5. Serosa
*   The outermost layer is the serosa, which completely envelopes the ileum. It consists of loose connective tissue covered by a single layer of mesothelium derived from the visceral peritoneum.

---

### Differentiating Segments of the Small Intestine

| Histological Feature | Duodenum | [[Jejunum]] | Ileum |
| :--- | :--- | :--- | :--- |
| **Villi** | Broad, leaf-like | Tall, tongue-shaped | Short, thin, finger-like |
| **Goblet Cells** | Few | Moderate | Abundant |
| **Submucosa** | Contains Brunner's glands | Empty (No distinct glands/nodules) | Contains extensions of Peyer's patches |
| **Plicae Circulares** | Present | Very tall, prominent, closely packed | Sparse, virtually absent distally |

---

### Applied and Clinical Anatomy

*   **Typhoid Ulcers**: Infection by *Salmonella typhi* heavily involves the ileum. The bacteria cause swelling and ulceration of the mucosa overlying the Peyer's patches. Because the lymphatic nodules are oriented longitudinally along the antimesenteric border, typhoid ulcers are longitudinal. Consequently, when they heal, they usually do not result in strictures or intestinal obstruction.
*   **[[Meckel's diverticulum]]**: A congenital anomaly representing the persistent proximal part of the vitellointestinal duct. It is found on the antimesenteric border of the ileum in roughly 2% of subjects, typically measuring 2 inches long, and is located about 2 feet proximal to the [[ileocecal valve]]. It may contain ectopic gastric mucosa, leading to ulceration and bleeding.

---

### Mnemonic for the Ileum

To easily recall the core histological and clinical features of the Ileum, remember the word **I L E U M**:
*   **I** – **I**mmune nodules present as massive Peyer's patches
*   **L** – **L**ongest part of the small intestine
*   **E** – **E**mpty of Brunner's glands
*   **U** – **U**lcers typically longitudinal in Typhoid fever
*   **M** – **M**icrovilli, **M**-cells, and abundant **M**ucus from Goblet cells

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
