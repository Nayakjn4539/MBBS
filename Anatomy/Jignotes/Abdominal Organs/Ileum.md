---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 659
---

# Ileum

### Gross Anatomy of the Ileum

The ileum is the distal, highly coiled portion of the small intestine, extending from the jejunum to the ileocaecal junction where it opens into the large intestine (caecum). 
*   **Length:** Approximately 3.5 meters.
*   **Location:** Primarily occupies the lower and right parts of the abdominal cavity (right iliac fossa) and the pelvis.
*   **Fixity:** Suspended by the mesentery and freely mobile. 

### Histological Structure

The wall of the ileum consists of four classic layers: mucosa, submucosa, muscularis externa, and serosa.

**1. Mucosa**
*   **Epithelium:** Lined by simple columnar epithelium with a striated border (microvilli) for absorption, interspersed with numerous goblet cells for mucus secretion.
*   **Plicae Circulares (Valves of Kerckring):** Permanent circular folds of the mucosa and submucosa. In the ileum, they are smaller, sparse, and almost entirely absent in the terminal segment.
*   **Villi:** Short, thin, and finger-like mucosal projections containing a central lacteal (lymphatic capillary). 
*   **Lamina Propria:** Highly cellular connective tissue containing intestinal glands known as crypts of Lieberkuhn. The most defining feature of the ileum is the presence of large aggregations of lymphatic nodules called Peyer's patches. These patches act as gut-associated lymphatic tissue (GALT). The epithelium overlying them contains specialized M-cells for antigen presentation.
*   **Muscularis Mucosae:** A thin layer of smooth muscle that is often disrupted or absent at the sites where large Peyer's patches extend from the lamina propria into the submucosa.

**2. Submucosa**
*   Composed of dense irregular connective tissue.
*   Contains blood vessels, lymphatics, and the submucosal (Meissner's) nerve plexus.
*   *Key Identification Feature:* Lacks Brunner's glands (which are exclusive to the duodenum).

**3. Muscularis Externa**
*   Consists of an inner circular layer and an outer longitudinal layer of smooth muscle.
*   The myenteric (Auerbach's) nerve plexus is located between these two layers to regulate peristalsis.

**4. Serosa**
*   The outermost layer, covered entirely by a layer of visceral peritoneum (simple squamous mesothelium) supported by connective tissue.

> [!warning] Diagram Alert
> Cross-section of the ileum highlighting finger-like villi, Peyer's patches in the lamina propria extending into the submucosa, and the four histological layers

### Blood Supply and Lymphatic Drainage

*   **Arterial Supply:** Supplied by the ileal branches of the [[superior mesenteric artery]]. Within the mesentery, these branches unite to form complex networks called arterial arcades. In the ileum, there are typically 3 to 6 tiers of arcades. The terminal straight vessels arising from these arcades (*vasa recta*) are short and numerous.
*   **Venous Drainage:** Blood drains into the superior mesenteric vein, which subsequently joins the splenic vein behind the neck of the pancreas to form the portal vein.
*   **Lymphatic Drainage:** Lymph drains into the mesenteric lymph nodes and ultimately into the superior mesenteric nodes.

### Embryological Development

The ileum develops entirely from the embryonic midgut. Specifically, it forms from the post-arterial segment of the primary midgut loop, which undergoes a 270-degree counterclockwise rotation during physiological herniation and reduction.

### Comparison of Jejunum and Ileum

| Feature | Jejunum | Ileum |
| :--- | :--- | :--- |
| **Location** | Upper and left parts of the intestinal area | Lower and right parts of the intestinal area |
| **Wall Thickness** | Thicker and more vascular | Thinner and less vascular |
| **Lumen** | Wider and often empty | Narrower and often loaded with contents |
| **Mesentery Fat** | Less abundant (translucent "windows" present) | More abundant (no windows) |
| **Arterial Arcades** | 1 to 2 tiers | 3 to 6 tiers |
| **Vasa Recta** | Longer and fewer | Shorter and more numerous |
| **Circular Folds** | Larger, more prominent, closely set | Smaller, sparse, or absent distally |
| **Villi** | Large, thick, leaf-like | Shorter, thinner, finger-like |
| **Peyer's Patches** | Absent | Present (large and numerous) |

### Clinical Anatomy

*   **[[Meckel's diverticulum]] (Diverticulum Ilei):** A persistent proximal remnant of the vitellointestinal duct. It appears as an outpocketing on the antimesenteric border of the ileum. 
    *   *Mnemonic for Meckel's Diverticulum (The Rule of 2s):* 
        *   **2** inches long
        *   **2** feet proximal to the ileocaecal valve
        *   **2**% occurrence in the population
        *   **2** times more common in men
        *   **2** types of ectopic tissue may be present (gastric or pancreatic)
*   **Intestinal Infections:** The ileocecal junction is the most common site for intestinal tuberculosis. Typhoid ulcers classically occur in the ileum; they form longitudinally along the antimesenteric border because they specifically target and inflame the Peyer's patches.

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
