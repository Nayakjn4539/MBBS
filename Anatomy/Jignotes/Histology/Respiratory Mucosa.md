---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 109
---

# Respiratory Mucosa

### General Overview and Function
The respiratory mucosa lines the conducting portion of the respiratory tract, serving a vital role in the conditioning of inhaled air by warming, moistening, and filtering it before it reaches the site of gas exchange. 

### Histological Structure of the Respiratory Mucosa
The mucosa is organized into distinct histological layers that work together to maintain a clear and functional airway:

*   **Lining Epithelium**: The defining feature of the respiratory mucosa is the ciliated pseudostratified columnar epithelium, commonly referred to simply as respiratory epithelium.
*   **Basement Membrane**: The epithelial cells rest on a notably thick, homogeneous [[basement membrane]], which is highly characteristic of the upper respiratory structures such as the [[trachea]].
*   **Lamina Propria**: This is a layer of [[loose connective tissue]] situated immediately deep to the basement membrane. It is highly vascularized to facilitate the warming of inhaled air. The lamina propria also contains elastic fibers, diffuse [[lymphocytes]], and aggregations of lymphatic follicles known as bronchus-associated lymphatic tissue (BALT). Additionally, it houses seromucous glands that secrete moisture to humidify the air and trap particles.

> [!warning] Diagram Alert
> structural organization of respiratory mucosa showing ciliated cells goblet cells basal cells and underlying lamina propria with glands

### Cell Types of the Respiratory Epithelium
The respiratory epithelium is composed of five distinct cell types that rest on the basal lamina:

1.  **Ciliated columnar cells**: These are the most abundant cells, extending through the full thickness of the epithelium. Each cell features approximately 250 short, hair-like cilia on its apical surface. These actively beat to form the mucociliary escalator, which propels trapped particulate matter and mucus upward toward the [[pharynx]] to protect the lungs.
2.  **[[Goblet cells]]**: These are flask-shaped, unicellular [[mucous glands]] scattered throughout the epithelium. On routine H&E staining, their apical portions appear empty, clear, or foamy because the mucinogen granules are washed out during tissue processing. Their primary function is the continuous secretion of mucus.
3.  **Basal cells**: Small, rounded cells situated closely along the basement membrane that do not reach the luminal surface. They function as germinal cells (or stem cells), dividing mitotically to replace all other epithelial cell types.
4.  **Brush cells**: Nonciliated columnar cells bearing blunt [[microvilli]] on their free surface. They function as receptor cells and form synapses with sensory nerve endings to monitor the quality of inhaled air.
5.  **Small granule cells**: Also known as Kulchitsky cells or K-cells, these reside in the basal layer. They function similarly to enteroendocrine cells of the gut, containing secretory granules filled with [[catecholamines]]. They require a silver stain for proper visualization.

*Mnemonic to remember the 5 cell types of the respiratory epithelium:*
**C**razy **G**irls **B**uy **B**ig **S**hoes 
(**C**iliated, **G**oblet, **B**asal, **B**rush, **S**mall granule)

### Regional Variations Along the Respiratory Tract
The structure of the respiratory mucosa gradually transitions as the airway narrows towards the [[respiratory zone]].

| Region | Epithelium Characteristics | Lamina Propria / Submucosal Features |
| :--- | :--- | :--- |
| **[[Nasal Cavity]]** | Classic ciliated pseudostratified columnar epithelium. | Highly vascular lamina propria containing small mucous acini and serous demilunes. |
| **Trachea & Bronchi** | Classic ciliated pseudostratified columnar epithelium with abundant goblet cells. | Contains prominent seromucous glands, robust elastic fibers, and discontinuous plates or rings of [[hyaline cartilage]]. |
| **Larger Bronchioles** | Transitions to simple ciliated columnar epithelium with fewer goblet cells. | [[Cartilage]] and seromucous glands are completely absent. A prominent [[smooth muscle]] layer appears. |
| **Terminal Bronchioles** | Lined by [[simple cuboidal epithelium]]. | Goblet cells are absent and replaced by nonciliated Clara cells (which secrete surface-active agent). |

### Clinical Correlations
*   **Squamous Metaplasia and Lung Cancer**: Toxic elements in cigarette smoke can induce [[metaplasia]], transforming the normal pseudostratified ciliated columnar epithelium into [[stratified squamous epithelium]]. Over time, this pathological alteration strongly predisposes the individual to develop [[squamous cell carcinoma]].
*   **Viral Infections (Common Cold)**: During viral infections, the highly vascular lamina propria of the nasal cavity becomes heavily edematous, physically blocking the airway and causing severe difficulty in breathing.
*   **[[Asthma]]**: An acute, episodic disease characterized by severe airway obstruction. It is histologically driven by a massive spasm of smooth muscles within the airway walls, intense mucosal inflammation, and the excessive secretion of mucus by goblet cells.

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
