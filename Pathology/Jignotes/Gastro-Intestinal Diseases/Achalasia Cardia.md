---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 568
---

# Achalasia Cardia

**Definition and Pathogenesis**
Achalasia Cardia is a motor disorder of the oesophagus characterized by the loss of intramural neurons (ganglion cells) in the wall of the oesophagus. This neural depletion leads to a failure of the lower esophageal sphincter to relax properly and a loss of normal peristalsis, causing functional obstruction.

**Etiology and Classification**
The condition is broadly divided into primary and secondary forms based on the underlying cause.

| Classification | Characteristics / Aetiology |
| :--- | :--- |
| **Primary Achalasia** | Most cases are idiopathic (unknown cause) and may sometimes be congenital in origin. |
| **Secondary Achalasia** | Acquired due to underlying diseases causing neural damage. Causes include [[Chagas Disease\|Chagas' disease]], neoplastic infiltration, viral infections, and neurodegenerative diseases. |

> **Mnemonic for Secondary Causes:** 
> Think **C-I-N-V** (Achalasia makes swallowing a **CINV** / "sin"):
> *   **C**hagas’ disease (an epidemic parasitosis caused by *[[Trypanosoma cruzi]]*)
> *   **I**nfiltration into the oesophagus (by gastric carcinoma or [[lymphoma]])
> *   **N**eurodegenerative diseases
> *   **V**iral infections

**Morphologic Features**

> [!warning] Diagram Alert
> Gross illustration of the esophagus showing a markedly dilated proximal segment tapering down into a narrowed, contracted terminal segment at the gastro-oesophageal junction (classic bird-beak appearance)

*   **Gross Appearance:** The hallmark gross feature is marked dilatation of the oesophagus located just *above* a short, contracted terminal segment. 
*   **Microscopic Changes:** 
    *   There is an absence or severe depletion of intramural neurons within the myenteric plexus.
    *   The muscularis propria of the oesophageal wall exhibits highly variable changes depending on the disease stage: it may be of normal thickness, **hypertrophied** (as a compensatory response to the distal obstruction), or markedly **thinned out** (due to massive progressive dilatation).

**Clinical Consequences and Complications**
The stasis of food and fluid in the dilated esophageal segment can lead to several downstream complications:
*   **Secondary Oesophagitis:** Inflammation of the oesophageal mucosa due to retained, decaying food contents.
*   **Oesophageal ulceration:** Arising from severe, prolonged mucosal irritation.
*   **Haematemesis:** Vomiting of blood secondary to the aforementioned mucosal ulcerations.
*   **Malignant Transformation:** [[Achalasia Cardia|Achalasia]] is a well-documented predisposing condition for the development of **[[Squamous cell carcinoma]]** of the oesophagus.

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
