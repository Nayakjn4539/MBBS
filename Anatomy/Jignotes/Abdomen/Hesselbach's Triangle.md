---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 579
---

# Hesselbach's Triangle

### Hesselbach's Triangle (Inguinal Triangle)

> [!warning] Diagram Alert
> boundaries of Hesselbachs triangle and inguinal region

**Hesselbach's triangle**, also known anatomically as the inguinal triangle, is a region of potential weakness located in the lower portion of the anterior abdominal wall. It serves as a major surgical and anatomical landmark, specifically regarding the diagnosis and surgical repair of inguinal hernias.

#### Boundaries
The triangle is demarcated by three distinct anatomical structures. 

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Medial** | Lateral border of the [[Rectus abdominis]] muscle |
| **Lateral** | Inferior epigastric vessels (artery and vein) |
| **Inferior (Base)** | [[Inguinal ligament]] (Poupart's ligament) |

*Mnemonic to remember the boundaries:*
Think of **R.I.P.** to remember what bounds Hesselbach's triangle!
*   **R**ectus abdominis (Medial)
*   **I**nferior epigastric vessels (Lateral)
*   **P**oupart's ligament / Inguinal ligament (Inferior)

#### Clinical Significance

The primary clinical importance of Hesselbach's triangle is its relationship to groin hernias. It is the specific site where a **Direct inguinal hernia** occurs. 

*   **Direct Inguinal Hernia:** 
    *   Occurs due to a weakness in the posterior wall of the inguinal canal.
    *   The protruding peritoneal sac pushes directly forward through Hesselbach's triangle.
    *   The neck of the hernial sac is always **medial** to the inferior epigastric vessels.
    *   If the hernia is large enough, the sac may emerge through the superficial (external) inguinal ring.
*   **Indirect Inguinal Hernia (For Contrast):**
    *   Follows the contents of the spermatic cord through the deep (internal) inguinal ring.
    *   The neck of the hernial sac lies **lateral** to the inferior epigastric vessels.

**Diagnostic Rule:** The inferior epigastric vessels are the definitive landmark for distinguishing between direct and indirect inguinal hernias surgically. 

#### Subdivision and Hernial Coverings
Hesselbach's triangle is subdivided into medial and lateral parts by the passage of the obliterated umbilical artery. The coverings of a direct inguinal hernia differ slightly depending on whether the hernia passes medial or lateral to this obliterated artery:

**1. Lateral Direct Inguinal Hernia Coverings:**
*   Extraperitoneal tissue
*   Fascia transversalis
*   Cremasteric fascia
*   External spermatic fascia
*   Skin

**2. Medial Direct Inguinal Hernia Coverings:**
*   Extraperitoneal tissue
*   Fascia transversalis
*   *Conjoint tendon* (replaces the cremasteric fascia seen laterally)
*   External spermatic fascia
*   Skin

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
