---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 575
---

# Linea Semilunaris

### Linea Semilunaris (Semilunar Line)

The **linea semilunaris**, also known as the ***Spigelian line***, is a bilateral, shallow, curved groove situated on the anterolateral abdominal wall. It anatomically corresponds to the lateral margin of the [[rectus sheath]].

#### Extent and Topography
*   **Superior Limit:** It begins superiorly at the tip of the **ninth costal cartilage**.
*   **Inferior Limit:** It descends in a curved manner to terminate inferiorly at the pubic tubercle.
*   **Surface Anatomy Visibility:** The groove is clearly visible externally in lean and muscular individuals. It becomes particularly prominent when the abdominal muscles are actively tensed, such as when the individual sits up from a supine lying position.

#### Anatomical Formation
The linea semilunaris marks the transitional boundary where the muscular fibers of the flat anterolateral abdominal muscles end and their respective aponeuroses begin to fuse, ultimately forming the rectus sheath that encapsulates the rectus abdominis muscle. The muscles contributing to this fascial transition include:
1.  External abdominal oblique 
2.  Internal abdominal oblique
3.  transversus abdominis

#### Clinical Anatomy
*   **Spigelian Hernia:** The aponeurotic tissue along the linea semilunaris can present a zone of partial abdominal wall weakness. A protrusion of an abdominal viscus or extraperitoneal fat through a defect in this specific area is referred to as a [[Spigelian hernia]]. 
*   **Diagnostic Challenge:** These hernias are relatively rare and frequently elusive to diagnose. They often present with vague abdominal complaints and lack obvious physical swelling, because the hernial sac typically remains deep to the intact aponeurosis of the external abdominal oblique muscle.

> [!warning] Diagram Alert
> surface anatomy of the anterior abdominal wall highlighting the linea semilunaris curving from the ninth costal cartilage down to the pubic tubercle lateral to the rectus abdominis muscle

#### Quick Reference Summary

| Feature | Anatomical Description |
| :--- | :--- |
| **Synonyms** | Semilunar line, Spigelian line |
| **Superior Attachment** | Tip of the 9th costal cartilage |
| **Inferior Attachment** | Pubic tubercle |
| **Defines the Boundary of** | Lateral margin of the rectus sheath |
| **Clinical Significance** | Site of Spigelian hernia |

**Mnemonic to Remember the Extent:**
To easily recall the exact landmarks of the Linea Semilunaris, just remember **"9 Pubs"**:
It runs from the **9**th costal cartilage down to the **Pub**ic tubercle.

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
