---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 567
---

# Hirschsprung disease

### Hirschsprung disease (Congenital Aganglionosis)

Hirschsprung disease is a developmental disorder of the [[enteric nervous system]] characterized by the complete absence of ganglion cells in the distal segment of the large intestine. This lack of innervation leads to functional obstruction, causing the proximal normal colon to undergo massive dilatation.

**Clinical Associations**
* Strongly associated with [[Down syndrome]] (Trisomy 21). 

**Diagnostic Biopsy Procedures**
Infants suspected of having this condition typically undergo one of two types of diagnostic biopsies to confirm the absence of ganglia:
1. **Full-thickness rectal biopsy** 
2. **Suction biopsy** (captures both the mucosa and submucosa)

**Morphologic Features**

*Gross Pathology*
A typical case presents with two distinct anatomical segments:
*   **Distal Narrow Segment:** The affected area which is rigid and completely aganglionic.
*   **Proximal Dilated Segment:** The functionally obstructed area that contains a normal number of ganglion cells but undergoes massive secondary dilatation and hypertrophy (megacolon).

> [!warning] Diagram Alert
> gross appearance of hirschsprung disease showing a distal narrowed aganglionic segment transitioning into a massively dilated proximal colon

*Microscopic Pathology*
The histopathological hallmark is the total absence of ganglion cells in the wall of the distal narrow segment. The missing cells normally populate three key neural plexuses:
1. **[[Hirschsprung Disease|Auerbach's plexus]]** (Myenteric plexus) – located between the two layers of the muscularis propria.
2. **Henle's plexus** (Deep submucosal plexus).
3. **Meissner's plexus** (Superficial mucosal plexus).

*Mnemonic to remember the missing plexuses: **HAM** (Wait, where's the HAM?)*
*   **H** = Henle's plexus
*   **A** = Auerbach's plexus
*   **M** = Meissner's plexus

Additionally, there is a marked prominence of hypertrophied, non-myelinated nerve fibres replacing the absent ganglia.

**Histochemical Staining**
*   **Acetylcholine esterase stain**: Staining for acetylcholine esterase activity is the gold standard confirmatory test. It heavily highlights the prominent, disorganized nerve trunks and confirms the diagnostic absence of ganglion cells.

**Classification Based on Segment Length**
Depending on the anatomical extent of the aganglionosis, Hirschsprung disease is classified into four distinct patterns:

| Pattern Type | Extent of Involvement | Key Features |
| :--- | :--- | :--- |
| **Classic form** | Distal colorectal region | Aganglionosis extends from the distal colorectum directly to the proximal dilated colon. |
| **Short segment form** | Rectum and rectosigmoid region | Aganglionosis is restricted to only a few centimeters of the rectum and rectosigmoid. |
| **Ultra-short form** | Very distal rectum | Extremely small affected segment; high risk of being missed on a routine suction biopsy. |
| **Long segment form** | Rectosigmoid to ileocaecal valve | Subtotal colonic involvement; occasionally extends into the small bowel. |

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
