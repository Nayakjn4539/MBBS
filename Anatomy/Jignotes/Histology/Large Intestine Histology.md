---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 123
---

# Large Intestine Histology

### Histological Organization of the Large Intestine

The large intestine primarily functions to absorb water and electrolytes and to produce mucin that lubricates the passage of feces. It encompasses the cecum, colon (ascending, transverse, descending, and sigmoid), [[rectum]], and [[anal canal]]. 

> [!warning] Diagram Alert
> Transverse section of the colon wall showing the mucosa, submucosa, muscularis externa with taenia coli, and serosa with appendices epiploicae

#### Distinguishing Macroscopic Features of the Colon
To easily identify the colon histologically and macroscopically, remember the mnemonic **HAT**:
*   **H** - **Haustra**: Sacculations or bulges in the wall of the colon caused by the shorter length of the longitudinal muscle bands.
*   **A** - **Appendices epiploicae**: Small, fat-filled peritoneal pockets attached to the outer surface of the colon.
*   **T** - **Taenia coli**: Three distinct, thickened bands of the outer longitudinal smooth muscle layer. 

---

### Microscopic Anatomy of the Colon

The wall of the colon consists of four classic histological layers: mucosa, submucosa, muscularis externa, and serosa/adventitia.

#### 1. Mucosa
The mucosa lacks plicae circulares and [[villi]], giving the inner surface a smooth appearance. It contains three sub-layers:
*   **Epithelium:** Lined by a [[simple columnar epithelium]] with a striated border (comprising [[microvilli]]) and a massive number of [[goblet cells]]. The goblet cells secrete mucus to lubricate solidifying fecal matter. 
    *   *Note:* Paneth cells are absent in the large intestine.
    *   Scattered enteroendocrine cells and caveolated tuft cells are also present.
*   **Lamina Propria:** Highly cellular connective tissue completely filled with straight, unbranched tubular glands called intestinal glands or [[crypts of Lieberkühn]]. 
    *   Contains a collagen table (thick collagen fibers regulating water/electrolyte transport) between the basal lamina and the epithelium.
    *   Possesses a pericryptal fibroblast sheath.
    *   Abundant discrete lymphatic nodules are regularly spaced, providing immune defense.
*   **Muscularis Mucosae:** A well-defined layer of smooth muscle separating the lamina propria from the submucosa.

#### 2. Submucosa
*   Composed of dense irregular connective tissue.
*   Contains larger [[blood vessels]], lymphatic vessels, and the submucosal plexus (Meissner's plexus) which provides autonomic innervation to the mucosa.

#### 3. Muscularis Externa
*   Consists of an inner circular layer and an outer longitudinal layer of [[smooth muscle]].
*   The outer longitudinal layer is not continuous; instead, it is condensed into three thick longitudinal bands called the taenia coli. 
*   The myenteric plexus (Auerbach's plexus) resides between the inner circular and outer longitudinal layers, controlling peristalsis.

#### 4. Serosa and Adventitia
*   The colon is covered by adventitia in its retroperitoneal portions (ascending and descending colon) and by serosa (visceral peritoneum) in its intraperitoneal portions (transverse and sigmoid colon).
*   The serosa features the characteristic appendices epiploicae (fat-filled peritoneal pouches).

---

### Regional Variations in the Large Intestine

#### Vermiform Appendix
The vermiform appendix is a blind-ended, narrow tubular extension of the cecum. 
*   **Mucosa:** Lined by simple columnar epithelium with microvilli, goblet cells, and specialized antigen-transporting M cells.
*   **Lamina Propria & Submucosa:** Heavily infiltrated by large and small lymphatic follicles (often featuring a germinal center), which frequently cross the muscularis mucosae into the submucosa. Because of this extensive lymphoid tissue, the appendix is often called the "abdominal tonsil". 
*   **Muscularis Externa:** Unlike the colon, the outer longitudinal muscle forms a complete, continuous coat (NO taenia coli are present).
*   **Lumen:** Often small, star-shaped, or entirely obliterated by lymphoid tissue in adults.

#### Rectum
*   Histologically similar to the colon but completely lacks taenia coli and appendices epiploicae.
*   The outer longitudinal smooth muscle layer forms a continuous, uniform sheet.
*   Contains abundant goblet cells and deep crypts of Lieberkühn.
*   The upper third is covered by serosa (peritoneum), while the lower portion is covered by adventitia.

#### Anal Canal
The anal canal measures about 4 cm in length and marks the terminal transition of the gastrointestinal tract.
*   **Epithelial Transition:** 
    1.  *Upper third:* Simple columnar epithelium (continuing from the rectum).
    2.  *Middle third:* Nonkeratinized stratified squamous epithelium.
    3.  *Lower third:* Keratinized stratified squamous epithelium (true skin) containing [[sebaceous glands]] and apocrine sweat glands.
*   **Major Landmarks:** The mucosa of the upper third features longitudinal folds called anal columns (columns of Morgagni). These fuse at their bases to form anal valves along the pectinate line. Further down lies the white line of Hilton, marking the junction between the middle and lower thirds.
*   **Sphincters:** The inner circular smooth muscle layer thickens dramatically to form the involuntary [[internal anal sphincter]]. The surrounding skeletal muscle forms the voluntary [[external anal sphincter]].
*   **Vascularity:** The submucosa contains prominent venous plexuses. Engorgement of these plexuses leads to internal hemorrhoids (above the pectinate line) or external hemorrhoids (below the pectinate line).

---

### Comparison Summary: Small Intestine vs. Large Intestine

| Feature | Small Intestine | Large Intestine |
| :--- | :--- | :--- |
| **Villi** | Present | Absent |
| **Plicae circulares** | Present (highly visible in jejunum) | Absent |
| **Goblet cells** | Present (increases distally) | Extremely abundant |
| **Paneth cells** | Present (at the base of crypts) | Absent |
| **Intestinal glands** | Present | Present (deeper and more densely packed) |
| **Muscularis externa** | Continuous outer longitudinal layer | Outer longitudinal layer forms taenia coli |
| **Appendices epiploicae** | Absent | Present |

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
