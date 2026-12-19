---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 654
---

# Duct of Wirsung

# Main Pancreatic Duct (Duct of Wirsung)

### Definition and Eponym
The Duct of Wirsung is the primary excretory duct of the exocrine pancreas, responsible for draining pancreatic juice (rich in digestive enzymes and bicarbonates) into the intestinal tract. It is named after Johann Georg Wirsung, a 17th-century German physician and anatomist.

### Embryological Development
The pancreas initially develops from two distinct endodermal outgrowths: the dorsal and ventral pancreatic buds. 
*   The main pancreatic duct is formed by the fusion of the distal portion of the duct of the dorsal pancreatic bud and the entire duct of the ventral pancreatic bud.
*   The proximal portion of the dorsal duct may persist as the accessory pancreatic duct (duct of Santorini).

### Course and Anatomical Relations
*   **Intrapancreatic Course:** The duct traverses the entire length of the pancreas, originating in the tail and running through the body and neck into the head.
*   **Junction with Biliary System:** As it courses through the head of the pancreas, it approaches the common bile duct. 
*   **Terminal Channel:** The duct of Wirsung and the common bile duct usually enter the duodenal wall together in a "Y" configuration, forming a 2–10 mm long common channel known as the Hepatopancreatic ampulla (ampulla of Vater). 
*   **Duodenal Opening:** This ampulla opens via a single orifice onto the medial wall of the descending (second) part of the duodenum at the summit of the Major duodenal papilla, which is located approximately 8 to 10 cm distal to the pylorus.

> [!warning] Diagram Alert
> course of the main pancreatic duct and its junction with the common bile duct at the major duodenal papilla

### Associated Sphincters
The terminal portion of the ductal system is heavily guarded by smooth muscle sphincters to regulate flow and prevent reflux:
*   ***Sphincter pancreaticus:*** A less developed, sometimes absent, ring of smooth muscle directly surrounding the terminal part of the main pancreatic duct.
*   ***Sphincter of Oddi (Sphincter ampullae):*** A prominent sphincter that surrounds the hepatopancreatic ampulla, regulating the combined flow of bile and pancreatic juice into the duodenum.

### Comparison of Pancreatic Ducts

| Feature | Main Pancreatic Duct (Wirsung) | Accessory Pancreatic Duct (Santorini) |
| :--- | :--- | :--- |
| **Embryological Origin** | Ventral duct + distal dorsal duct | Proximal dorsal duct |
| **Opening Site** | Major duodenal papilla | Minor duodenal papilla |
| **Anatomical Level** | Descending (2nd) part of duodenum, lower | Descending (2nd) part of duodenum, 2 cm above major papilla |
| **Biliary Connection** | Joins common bile duct | Does not join common bile duct |

**Mnemonic:** 
To remember the two ducts of the pancreas: 
**W**irsung is the **W**ide/Main duct.
**S**antorini is the **S**mall/Secondary duct.

### Clinical Anatomy & Applied Significance
*   **[[Acute pancreatitis]]:** If a gallstone lodges at the hepatopancreatic ampulla, it can simultaneously obstruct both the common bile duct and the duct of Wirsung. This obstruction causes a reflux of bile and pancreatic fluid into the pancreatic duct, triggering premature intraparenchymal activation of digestive enzymes, which leads to cell injury and acute pancreatitis.
*   **Double Duct Sign:** In cases of carcinoma of the head of the pancreas or periampullary carcinoma, the resulting obstruction compresses both the terminal common bile duct and the main pancreatic duct. Radiologically, this presents as simultaneous dilatation of both ducts, widely known as the "double duct sign".
*   **[[Pancreas divisum]]:** A congenital anomaly occurring when the dorsal and ventral pancreatic buds fail to fuse. Consequently, the main bulk of the pancreas drains via the dominant dorsal duct (accessory duct) into the minor duodenal papilla, while a very short ventral duct drains alongside the bile duct into the major duodenal papilla. This variant can restrict flow and predispose the patient to recurrent pancreatitis.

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
