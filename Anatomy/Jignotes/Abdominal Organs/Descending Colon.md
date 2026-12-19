---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 666
---

# Descending Colon

**Location and Extent**
*   The descending colon is a continuous segment of the large intestine that extends from the left colic flexure (splenic flexure) down to the pelvic brim, where it continues as the sigmoid colon. 
*   It descends vertically in the left lateral (flank) region before entering the left iliac region.
*   It is characterized by having the smallest overall luminal diameter compared to the rest of the colon, making its appearance somewhat featureless during endoscopic examination. 

**Cardinal Features of the Descending Colon**
Like the majority of the large intestine, the descending colon exhibits three characteristic gross anatomical features:
1.  **Taenia coli**: Three thickened, narrow bands of outer longitudinal smooth muscle fibers. 
2.  **Haustrations**: Sacculations or outward pouchings of the colon wall. In the descending colon, the haustra tend to be shorter and thicker, producing a relatively circular lumen in cross-section.
3.  **Appendices epiploicae (Omental appendices)**: Small, fat-filled pouches of peritoneum on the outer surface of the colon.

**Peritoneal Relations**
*   The descending colon is a **retroperitoneal** organ (partially covered by peritoneum only on its anterior and lateral surfaces). 
*   Its posterior surface lacks a peritoneal covering and is directly attached to the posterior abdominal wall.
*   The **left paracolic gutter** is a peritoneal depression that runs longitudinally along its lateral border, allowing fluids to track vertically within the abdominal cavity.

**Anatomical Relations**
The descending colon lies intimately against several important muscles, nerves, and vessels of the posterior abdominal wall. 

| Aspect | Related Structures |
| :--- | :--- |
| **Anterior** | Coils of the small intestine, anterior abdominal wall. |
| **Posterior (Muscles)** | Transversus abdominis, Quadratus lumborum, Psoas major, Iliacus. |
| **Posterior (Nerves)** | Subcostal nerve, Iliohypogastric nerve, Ilio-inguinal nerve, Lateral femoral cutaneous nerve, Femoral nerve, Genitofemoral nerve. |
| **Posterior (Vessels)** | Left gonadal artery, Left gonadal vein. |
| **Posterior (Bones/Viscera)** | Left kidney (lower pole), Iliac crest. |

> **Mnemonic to remember the Posterior Nerves related to the Descending Colon:**
> *“**S**illy **I**guanas **I**ngest **L**eafy **F**erns **G**reedily”*
> **S**ubcostal, **I**liohypogastric, **I**lio-inguinal, **L**ateral femoral cutaneous, **F**emoral, **G**enitofemoral.

> [!warning] Diagram Alert
> anatomical relations and blood supply of the descending colon

**Blood Supply and Lymphatic Drainage**
*   **Arterial Supply:** The descending colon is supplied by the **[[Inferior mesenteric artery]]**. Specifically, the descending branch of the left colic artery forms anastomotic arcades (the marginal artery) to supply this region.
*   **Venous Drainage:** Venous blood drains via the left colic vein into the **[[Inferior mesenteric vein]]**, which eventually joins the portal venous system.
*   **Lymphatic Drainage:** Lymph drains into the left colic lymph nodes, eventually reaching the inferior mesenteric nodes.

**Nerve Supply**
*   **Parasympathetic:** Motor innervation is supplied by the pelvic splanchnic nerves (S2, S3, S4).
*   **Sympathetic:** Vasomotor and pain fibers are derived from the lumbar splanchnic nerves. Pain impulses from the descending colon travel backward through these sympathetic pathways. 

**Embryology**
*   The descending colon develops exclusively from the **Hindgut**.
*   During the complex rotation and fixation of the gut loop, the descending colon's mesentery fuses with the posterior abdominal wall, making it secondarily retroperitoneal. 

**Microanatomy (Histology)**
*   **Mucosa:** Lined by a simple columnar epithelium equipped with a striated border (microvilli) and abundant goblet cells to secrete lubricating mucin. It lacks villi and Paneth cells but features deep, straight intestinal glands (Crypts of Lieberkühn).
*   **Submucosa:** Composed of dense irregular connective tissue hosting solitary lymphatic follicles (nodules).
*   **Muscularis Externa:** Consists of an inner circular smooth muscle layer and an outer longitudinal layer that is condensed into the distinct taenia coli.
*   **Serosa/Adventitia:** The anterior and lateral surfaces are covered by serosa (peritoneum), which forms the appendices epiploicae, while the posterior surface is bound by adventitia.

**Surface Marking**
*   The descending colon is mapped on the surface by drawing two parallel lines 2.5 cm apart.
*   It begins superiorly at the 8th costal cartilage (left colic flexure), runs vertically downwards immediately lateral to the left lateral vertical plane, and terminates inferiorly at the fold of the groin (inguinal ligament).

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
