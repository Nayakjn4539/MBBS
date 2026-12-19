---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 660
---

# Ileocecal Valve

### Ileocecal Valve (Ileal Papilla)

The ileocecal valve is an important anatomical landmark and functional structure located at the junction of the small and large intestines, specifically between the terminal [[ileum]] and the cecum. It regulates the passage of intestinal contents and prevents the retrograde flow of fecal matter from the colon back into the small intestine.

#### Surface Anatomy & Location
Accurate surface marking of the ileocecal valve is highly relevant for clinical examinations and surgical interventions:
*   **Surface Marking:** The ileocecal orifice (or valve) is marked precisely at the point of intersection between the **right lateral plane** and the **transtubercular plane**. 
*   **Quadrant:** It lies in the right iliac fossa of the abdominal cavity.

#### Gross & Endoscopic Appearance
The anatomical appearance of the valve differs between a living subject and a cadaveric specimen:
1.  **In Vivo (Endoscopic) Appearance:** During colonoscopy, the structure is commonly referred to as the **ileal papilla**. It typically presents as a distinct *bilabial* (two-lipped) structure projecting into the distal cecum. It is visualized in the lower half of the cecum, situated just proximal to the characteristic trefoil confluence of the three taeniae coli.
2.  **Postmortem Appearance:** In a cadaveric state, it commonly takes on a labial form, characteristically presenting with distinct upper and lower **ileocaecal lips** bounding a slit-like orifice.

> [!warning] Diagram Alert
> illustration showing the coronal section of the cecum highlighting the ileal papilla upper and lower lips of the ileocecal valve and the appendicular orifice situated below it

#### Important Anatomical Relationships
The ileocecal valve serves as a crucial reference point for locating other significant embryological and anatomical structures in the gastrointestinal tract:

| Structure | Anatomical Relationship to Ileocecal Valve |
| :--- | :--- |
| **Appendicular Orifice** | Located approximately 2 cm below the ileocecal orifice on the posteromedial wall of the cecum. |
| **[[Meckel's diverticulum]]** | A persistent proximal part of the vitellointestinal duct, typically situated about **2 feet (60 cm)** proximal to the ileocaecal valve along the antimesenteric border of the ileum. |

*Note: The orifice of the appendix is guarded by its own mucosal fold, the valve of Gerlach, distinguishing it from the labial lips of the ileocecal valve*.

#### Clinical & Surgical Significance
*   **Sphincter Mechanism:** Anatomical and histological evidence suggests the presence of a sphincter mechanism at the human ileocecal junction. This prevents bacterial overgrowth in the terminal ileum by minimizing reflux of colonic contents.
*   **Landmark for Intussusception:** The ileocecal valve is a common transition point for *ileocolic intussusception*, where the terminal ileum telescopes through the valve into the cecum, causing obstruction and potential strangulation. 

**Mnemonic for Meckel's Diverticulum (Rule of 2s):**
To remember the relationship of Meckel's diverticulum to the ileocecal valve, use the **Rule of 2s**:
*   Occurs in **2**% of the population.
*   Is typically **2** inches long.
*   Is located **2** feet proximal to the ileocecal valve.
*   Contains **2** types of ectopic tissue (gastric or pancreatic).
*   Presents most commonly before **2** years of age.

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
