---
status: pending
tags: []
subject: Anatomy
topic: Oesophagus
up: 493
---
# Oesophageal Lymph Nodes

### Oesophageal Lymph Nodes and Lymphatic Drainage

> [!warning] Diagram Alert
> Flowchart illustrating the regional lymphatic drainage of the cervical thoracic and abdominal parts of the oesophagus into their respective regional lymph nodes

The lymphatic drainage of the oesophagus is highly interconnected and clinically significant due to the extensive, longitudinally continuous submucosal lymphatic system and intermuscular lymphatic plexuses. Both of these plexuses receive lymph from all layers of the oesophageal wall. A unique characteristic of this system is its bidirectional flow, which plays a major role in the aggressive metastatic spread of oesophageal carcinoma.

#### Regional Lymphatic Drainage

The lymphatic drainage of the oesophagus is divided regionally based on its anatomical parts, draining into distinct groups of [[lymph nodes]]:

| Oesophageal Region | Primary Draining Lymph Nodes | Associated Structures / Notes |
| :--- | :--- | :--- |
| **Cervical Oesophagus** | Deep cervical nodes, paratracheal nodes, para-oesophageal nodes, supraclavicular nodes | Efferent vessels drain either directly or via paratracheal nodes into the deep cervical chain. |
| **Thoracic Oesophagus** | [[Thoracic duct]] (directly), paratracheal nodes, retrotracheal nodes, subcarinal nodes, right recurrent laryngeal nodes | Drain extensively into nodes grouped around the [[trachea]] and carina within the [[mediastinum]]. |
| **Abdominal Oesophagus** | Nodes along the left gastric artery, coeliac nodes, nodes of the lesser curvature of the [[stomach]] | Lymph drains downwards into the primary lymph nodes supplying the upper abdominal viscera. |

#### Mnemonic for Oesophageal Lymphatic Drainage

To easily remember the general regional drainage from top to bottom:
***"Cervix is Deep, Thorax is Central, Abdomen is Gastric"***
*   **Cervix is Deep:** Cervical oesophagus drains to deep cervical nodes.
*   **Thorax is Central:** Thoracic oesophagus drains to central mediastinal nodes (e.g., subcarinal nodes, paratracheal nodes).
*   **Abdomen is Gastric:** Abdominal oesophagus drains to nodes along the left gastric artery.

#### Clinical Significance and Pathological Correlation

*   **Bidirectional Lymph Flow:** Because of the continuous submucosal lymphatic plexus, lymph fluid can flow both upwards and downwards. This allows oesophageal carcinoma to spread extensively far beyond the primary tumor site.
*   **Metastatic Spread Pattern:** Due to this longitudinal communication, it is very common for cancers located in the lower thoracic oesophagus to metastasize downwards into the upper abdominal areas, specifically involving the coeliac nodes and left gastric nodes.
*   **Surgical Implications:** The extensive longitudinal spread means that surgical resection for oesophageal cancer often requires wide margins and extensive lymphadenectomy (lymph node clearance) across multiple regional zones to ensure proper oncological clearance.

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
