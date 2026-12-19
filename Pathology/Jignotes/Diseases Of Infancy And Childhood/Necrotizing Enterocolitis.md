---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 339
---

# Necrotizing Enterocolitis

### Necrotizing Enterocolitis (NEC)

Necrotizing enterocolitis (NEC) is a critical, life-threatening inflammatory and ischemic disease of the gastrointestinal tract that primarily affects the pediatric population, notably infants. It represents a severe condition that frequently requires specialized surgical management. 

#### Sites of Involvement
While necrotizing enterocolitis has the potential to involve any segment of the small intestine or large intestine, it displays a very strong predilection for specific anatomical regions. 
*   **Most Common Sites:**
    *   Terminal ileum.
    *   Cecum.
    *   Right colon.

> [!warning] Diagram Alert
> illustration of the pediatric gastrointestinal tract highlighting the terminal ileum, cecum, and right colon as the primary sites of NEC involvement

#### Morphologic Features
The pathological changes in necrotizing enterocolitis span from superficial mucosal injury to full-thickness bowel death. 

| Pathology Type | Key Features |
| :--- | :--- |
| **Gross Pathology** | - The affected bowel segment is markedly *distended*, *congested*, and *friable*.<br>- The bowel wall appears perilously thin, which is a strong macroscopic indicator of an impending intestinal perforation.<br>- In severe disease, the involved tissue becomes frankly gangrenous.<br>- Submucosal gas bubbles (clinical term: pneumatosis intestinalis) are visible in several areas of the affected bowel. |
| **Microscopic Pathology** | - The hallmark histological finding is mucosal coagulative necrosis or transmural coagulative necrosis.<br>- Extensive areas of hemorrhagic infarction are present in the congested portions of the bowel.<br>- Features include mucosal ulceration accompanied by dense bacterial colonization.<br>- Clear visualization of submucosal gas bubbles within the tissue layers. |

#### Reparative Changes
If the infant survives the acute phase, the bowel attempts to heal the injured segments. 
*   **Early Repair:** Shortly after the acute ischemic episode, healing begins with the formation of granulation tissue.
*   **Late Repair:** The granulation tissue ultimately matures into [[fibrosis]] (scarring), which can lead to long-term structural complications such as fibrous strictures in the bowel.

#### Major Complications
*   **Intestinal Perforation:** The perilously thin, necrotic bowel wall is highly prone to full-thickness rupture.
*   **[[Peritonitis]]:** Transmural necrosis and perforation lead to the leakage of bowel contents, causing severe, life-threatening inflammation of the peritoneal cavity.

#### Mnemonic for NEC
To quickly recall the classic features of this disease, remember **NEC**:
*   **N** - **N**ecrosis (mucosal coagulative necrosis or transmural coagulative necrosis).
*   **E** - **E**mphysema in the bowel wall (pneumatosis intestinalis or submucosal gas bubbles).
*   **C** - **C**ecum and terminal ileum are the classic targets.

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
