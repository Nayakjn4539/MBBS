---
status: pending
tags: []
subject: Physiology
topic: Gastro-Intestinal System
up: 602
---

# Parts of GI System

### Parts of the Gastrointestinal (GI) System

The gastrointestinal system (or digestive system) comprises the primary alimentary tract (a continuous hollow tube extending from the mouth to the anus) and the associated accessory glandular organs that empty their exocrine secretions into the tract.

> [!warning] Diagram Alert
> Gross anatomy of the entire gastrointestinal tract showing the mouth, esophagus, stomach, small intestine, large intestine, and accessory organs

#### 1. Primary Segments of the Alimentary Tract
The alimentary tract is functionally and anatomically divided into distinct segments responsible for ingestion, digestion, absorption, and excretion.

| Segment | Components / Subdivisions | Primary Function |
| :--- | :--- | :--- |
| **Mouth (Oral Cavity)** | Teeth, [[Tongue]], Palate | Mechanical disruption of food (chewing), mixing with saliva, and initiation of digestion. |
| **[[Pharynx]]** | [[Nasopharynx]], [[Oropharynx]], [[Laryngopharynx]] | Common pathway for food and air; initiates the involuntary swallowing reflex. |
| **Esophagus** | Upper third (striated muscle), lower two-thirds (smooth muscle) | Rapidly transports the food bolus from the pharynx to the stomach. |
| **Stomach** | Cardia, Fundus, Body, Antrum, Pylorus | Temporary storage of food, mechanical grinding, and mixing with gastric juice (acid and pepsin) to form chyme. |
| **[[Parts of GI System\|Small Intestine]]** | 1. **Duodenum** <br>2. **Jejunum** <br>3. **Ileum** | Major site for chemical digestion and absorption of nutrients, water, and [[Normal maintenance fluid and electrolyte requirements\|electrolytes]]. |
| **Large Intestine** | Cecum, Ascending colon, Transverse colon, Descending colon, Sigmoid colon | Reabsorption of fluid and electrolytes, bacterial fermentation, and processing of fecal matter. |
| **Rectum** & **Anus** | Anal canal | Temporary storage of waste products and controlled elimination (defecation). |

#### 2. Accessory Glandular Organs
These are blind-ending solid glandular structures derived from the gut that empty their essential secretions directly into the GI lumen via ducts.

*   **[[Salivary Glands]]**: The parotid glands, submandibular glands, and sublingual glands secrete saliva (containing mucin and salivary amylase) to lubricate food and begin carbohydrate digestion.
*   **Liver**: The largest gland in the body. Produces [[bile]] (containing [[bile acids]] and [[bile salts]]) which is critical for the emulsification and absorption of dietary [[lipids]].
*   **[[Bilirubin Metabolism|Gallbladder]]**: Stores, concentrates, and releases bile into the duodenum following a meal.
*   **[[Exocrine Pancreas]]**: Secretes an alkaline, bicarbonate-rich [[pancreatic juice]] containing essential digestive enzymes (e.g., pancreatic lipase, [[trypsin]], [[pancreatic amylase]]) into the duodenum.

#### 3. Gastrointestinal Sphincters
The tract is compartmentalized by specialized rings of smooth or skeletal muscle called sphincters. They regulate the forward flow of luminal contents, optimize digestion time, and prevent retrograde flow (reflux).

1.  **[[Upper Esophageal Sphincter]] (UES)**: Prevents air entry into the esophagus during breathing.
2.  **[[Lower Esophageal Sphincter]] (LES)**: Protects the esophageal mucosa from acidic gastric reflux.
3.  **Pyloric Sphincter (Pylorus)**: Controls the gradual emptying of chyme into the duodenum.
4.  **Ileocecal Valve**: Retains colonic contents (and massive amounts of bacteria) in the large intestine and prevents backflow into the sterile ileum.
5.  **Internal Anal Sphincter**: Smooth muscle (involuntary control).
6.  **External Anal Sphincter**: Skeletal muscle (voluntary control for delaying defecation).

> **Mnemonic for the order of GI Sphincters:**
> **U**ncle **L**ouie **P**ukes **I**n **A**ll **A**lleys
> **U**pper esophageal, **L**ower esophageal, **P**yloric, **I**leocecal, **A**nal (internal), **A**nal (external)

#### 4. Histological Organization of the GI Wall
Throughout the entire hollow portion of the GI tract, the wall shares a common structural organization consisting of four primary layers, from the innermost lumen outward:

> [!warning] Diagram Alert
> Cross-section of the intestinal wall illustrating the mucosa, submucosa, muscularis externa, and serosa, along with the myenteric and submucosal plexuses

1.  **Mucosa**: The innermost layer that faces the nutrients. It is subdivided into:
    *   *Epithelium*: Single layer of columnar cells specialized for absorption and secretion.
    *   *Lamina propria*: Loose connective tissue housing [[blood vessels]], lymphatics, and immune cells (e.g., Peyer's patches).
    *   *Muscularis mucosa*: A thin layer of smooth muscle that shapes the mucosal folds.
2.  **Submucosa**: A thick layer of connective tissue providing structural support. It contains larger blood vessels, lymphatics, and the **Submucosal plexus** (also known as Meissner's plexus), a vital component of the [[enteric nervous system]] that primarily controls glandular secretion.
3.  **Muscularis Externa**: Responsible for gastrointestinal motility (e.g., [[peristalsis]] and [[segmentation]]).
    *   *Inner circular muscle layer*: Narrows the lumen.
    *   *Outer longitudinal muscle layer*: Shortens the tube.
    *   *Note:* The **Myenteric plexus** (or [[Hirschsprung Disease|Auerbach's plexus]]) is sandwiched between these two muscle layers and predominantly regulates GI motility.
4.  **Serosa** (or **Adventitia**): The outermost layer of connective tissue, often covered by a single layer of squamous mesothelial cells, which acts as a protective wrapping.

> **Mnemonic for the Layers of the GI Wall (Inner to Outer):**
> **M**. **S**. **M**akes **S**oup
> **M**ucosa, **S**ubmucosa, **M**uscularis externa, **S**erosa

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
