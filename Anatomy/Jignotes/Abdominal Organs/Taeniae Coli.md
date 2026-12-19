---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 663
---

# Taeniae Coli

The **taeniae coli** (singular: *taenia coli*) are three separate longitudinal ribbons of [[smooth muscle]] located on the outside of the ascending, transverse, descending, and sigmoid colons. They are a cardinal gross anatomical feature used to distinguish the large intestine from the small intestine.

#### Histological Origin
*   The taeniae coli are formed by the marked thickening and condensation of the outer longitudinal layer of the muscularis externa of the large intestine.
*   Unlike the small intestine, where the outer longitudinal muscle forms a continuous complete layer, in the colon, it is primarily concentrated into these three distinct bands. 

#### The Three Taeniae Coli
The three bands are named according to their relationships and attachments on the transverse colon:
1.  **Taenia Libera (Free Taenia):** This band is not attached to any mesentery or omental appendages. It is placed anteriorly in the ascending and descending colon, and inferiorly in the transverse colon.
2.  **Taenia Mesocolica (Mesocolic Taenia):** This band is located at the site of attachment of the mesocolon (e.g., transverse mesocolon, sigmoid mesocolon). 
3.  **Taenia Omentalis (Omental Taenia):** This band is situated at the site where the omental appendages (appendices epiploicae) and the greater omentum attach.

> [!warning] Diagram Alert
> cross section of the colon demonstrating the three taeniae coli and their respective attachments to the mesocolon and greater omentum

#### Anatomical Course and Extent
*   **Origin:** The three taeniae coli begin at the base of the vermiform appendix. At the cecum, they converge to form a characteristic 'trefoil' pattern on the cecal wall.
*   **Course:** They run continuously along the cecum, ascending colon, transverse colon, descending colon, and sigmoid colon. 
*   **Termination:** At the rectosigmoid junction, the taeniae become wider and ultimately coalesce to form a continuous, complete circumferential longitudinal muscle layer around the [[rectum]].

#### Functions and Physiological Significance
*   **Formation of Haustra:** The taeniae coli are significantly shorter than the actual length of the large intestine. Because of this length discrepancy, the colon becomes puckered into sacculations or bulges known as haustra.
*   **Motility:** Contraction of the taeniae coli, working in concert with the inner circular muscle layer, facilitates the movement of fecal matter through the colon (peristalsis and haustral churning).

#### Clinical and Surgical Importance
*   **Appendicectomy Landmark:** Because all three taeniae converge exactly at the base of the appendix, surgeons use them as a highly reliable, anatomical "pointer" or "guide" to locate the appendix during an appendicectomy, especially when the appendix is hidden (e.g., retrocecal position).
*   **Identifying the Bowel:** In abdominal surgery, the presence of taeniae coli allows a surgeon to instantly differentiate the large intestine from the small intestine.

#### Absence of Taeniae Coli
It is highly exam-relevant to know exactly where in the gastrointestinal tract the taeniae coli are **absent**. They are entirely absent in the:
1.  Small Intestine (Duodenum, Jejunum, Ileum)
2.  Vermiform Appendix
3.  Rectum
4.  Anal Canal

#### Anatomical Summary Table

| Feature | Description |
| :--- | :--- |
| **Tissue Type** | Smooth muscle |
| **Layer of Gut Wall** | Outer longitudinal layer of muscularis externa |
| **Number of Bands** | Three (Libera, Mesocolica, Omentalis) |
| **Starting Point** | Base of the vermiform appendix |
| **Ending Point** | Rectosigmoid junction |
| **Key Resulting Structure** | Haustra (sacculations of the colon) |

#### Mnemonic
To remember the names of the three Taeniae Coli, remember that they **MOL**d the shape of the colon:
*   **M** = **M**esocolica (attached to mesocolon)
*   **O** = **O**mentalis (attached to omentum/appendices)
*   **L** = **L**ibera (free)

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
