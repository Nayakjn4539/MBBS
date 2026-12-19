---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 665
---

# Transverse Colon

### Gross Anatomy and Location
The transverse colon is the longest and most mobile part of the large intestine. It measures approximately **50 cm** in length and extends transversely across the abdomen, connecting the ascending colon to the descending colon. 
*   **Extent:** It begins at the right colic flexure (hepatic flexure) and ends at the left colic flexure (splenic flexure). 
*   **Configuration:** Despite its name, it does not run strictly transversely. It hangs low as a loop to a variable extent, frequently reaching the umbilical region or even the pelvis, before ascending towards the left hypochondrium.
*   **Mobility:** It has a wide range of mobility due to its suspension by the [[transverse mesocolon]], which attaches it to the anterior border of the pancreas.

### Anatomical Relations
*   **Anteriorly:** Greater omentum and the anterior abdominal wall. (The transverse colon and its mesocolon adhere to the posterior two layers of the greater omentum).
*   **Posteriorly:** Second part of the duodenum, head of the pancreas, and coils of the small intestine.
*   **Superiorly:** Greater curvature of the stomach, gastrocolic ligament, liver, and gallbladder.

> [!warning] Diagram Alert
> Anterior and posterior relations of the transverse colon showing its suspension by the transverse mesocolon

### Embryological Subdivisions and Differences
The transverse colon represents a critical junction in the gastrointestinal tract where the embryonic midgut transitions into the embryonic hindgut. This dual developmental origin is reflected in its bipartite anatomical characteristics.

| Feature | Right Two-Thirds | Left One-Third |
| :--- | :--- | :--- |
| **Development** | Midgut | Hindgut |
| **Position & Course** | Descends downwards and medially toward the umbilicus | Ascends upwards and laterally to the left hypochondrium |
| **Arterial Supply** | Middle colic artery (branch of [[superior mesenteric artery]]) | Ascending branch of the left colic artery (branch of [[inferior mesenteric artery]]) |
| **Parasympathetic Nerve Supply** | Vagus nerve | Pelvic splanchnic nerves (S2, S3, S4) |

### Vascular Supply and Innervation
*   **Arterial Supply:** The dual arterial supply (middle colic artery and left colic artery) heavily anastomoses along the mesenteric border to form the **Marginal Artery of Drummond**. This continuous arterial arcade ensures collateral circulation to the colon.
*   **Venous Drainage:** Venous return parallels the arterial supply. The right two-thirds drain into the superior mesenteric vein, while the left one-third drains into the inferior mesenteric vein. Both ultimately empty into the portal venous system.
*   **Lymphatic Drainage:** Lymph drains into the middle colic lymph nodes (for the proximal two-thirds) and the left colic lymph nodes (for the distal one-third), ultimately reaching the superior and inferior mesenteric nodes, respectively.

### Histological Features
The wall of the transverse colon presents the four classical histological layers of the gastrointestinal tract, tailored for water absorption and fecal lubrication:
1.  **Mucosa:** Lined by a simple columnar epithelium with numerous mucin-secreting **goblet cells**. Absorptive cells possess a striated border (microvilli). **Villi and Paneth cells are completely absent.** The lamina propria is packed with short, simple tubular glands called **crypts of Lieberkühn**.
2.  **Submucosa:** Consists of dense irregular connective tissue, housing blood vessels, lymphatics, and the submucosal (Meissner's) nerve plexus.
3.  **Muscularis Externa:** Comprises an inner circular layer and a modified outer longitudinal layer. The outer longitudinal smooth muscle fibers are condensed into three thick, distinct bands known as **taenia coli**. Because the taeniae are shorter than the bowel itself, the colon forms sacculations or **haustra**. 
4.  **Serosa:** The outermost layer is a serous membrane (visceral peritoneum) that features small, fat-filled, peritoneum-covered outpouchings known as **appendices epiploicae** (omental appendices).

### Surface Anatomy
The transverse colon can be projected onto the anterior abdominal wall via specific surface markings:
*   It is marked by two parallel lines **5 cm apart**.
*   **Starting Point:** Upper part of the 9th right costal cartilage (right colic flexure).
*   **Course:** Runs downwards and medially to the umbilicus, then curves upwards and laterally, crossing both the transpyloric plane and the left lateral vertical plane.
*   **Ending Point:** 8th left costal cartilage (left colic flexure).

### Clinical and Radiological Anatomy
*   **Endoscopic Appearance:** During a colonoscopy, the interior of the transverse colon presents a characteristic **triangular appearance** of the lumen, which is conferred by the distinct arrangement of the haustra and taenia coli.
*   **Radiological Misinterpretation:** Because of its mobility and tendency to loop inferiorly, an air-filled transverse colon can sometimes become interposed between the liver and the diaphragm (Chilaiditi's sign), which may mimic free intraperitoneal air (pneumoperitoneum) on plain radiographs.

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
