---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 571
---

# Inguinal Ligament

The inguinal ligament is a thick, folded, and fibrous band located in the lower portion of the anterior abdominal wall. It forms a critical anatomical boundary separating the abdominal cavity from the lower limb.

### Formation and Extent
*   **Origin/Formation:** It is formed by the lower free border of the aponeurosis of the external oblique muscle, which folds inwards and backwards upon itself.
*   **Extent:** It extends obliquely from the anterior superior iliac spine (ASIS) to the pubic tubercle.
*   **Contour:** The ligament presents a downward convexity. This convex shape is maintained by the continuous downward pull exerted by the attachment of the deep fascia of the thigh, known as the [[fascia lata]].

> [!warning] Diagram Alert
> anatomy of the inguinal ligament showing its attachments extensions and the superficial inguinal ring

### Extensions and Modifications
As the inguinal ligament attaches to the pubic region, it gives off several important fibrous extensions that reinforce the groin area:
1.  **Lacunar Ligament (Gimbernat's Ligament):** A triangular extension passing backwards and upwards from the medial end of the inguinal ligament to attach to the pecten pubis.
2.  **Pectineal Ligament (Cooper's Ligament):** A strong fibrous band extending laterally from the base of the lacunar ligament along the iliopectineal line.
3.  **Reflected Part of the Inguinal Ligament:** Fibres that pass upwards and medially from the superficial inguinal ring to interlace with the linea alba.

### Important Anatomical Landmarks
It is highly important to distinguish between two closely related midpoints on the surface anatomy of the groin:
*   **Midpoint of the Inguinal Ligament:** The exact center of the ligament itself, located midway between the anterior superior iliac spine (ASIS) and the pubic tubercle.
*   **Mid-inguinal Point:** Located midway between the anterior superior iliac spine (ASIS) and the pubic symphysis. 

### Structural Relations & Boundaries
The inguinal ligament participates in forming vital boundaries for several anatomical spaces:
*   **[[femoral triangle]]:** The ligament forms the superior boundary (base) of the femoral triangle in the upper thigh.
*   **[[inguinal canal]]:** The grooved upper surface of the medial half of the inguinal ligament forms the floor of the inguinal canal, lodging the spermatic cord in males or the round ligament of the uterus in females. 

### Muscle and Fascial Attachments
The inguinal ligament serves as an anchoring point for various muscles and fascial layers of the abdomen and lower limb.

| Structure | Attachment Site on the Inguinal Ligament |
| :--- | :--- |
| **Internal oblique muscle** | Arises from the lateral two-thirds of the upper surface. |
| **Transversus abdominis muscle** | Arises from the lateral one-third of the upper surface. |
| **Cremaster muscle** | Arises from the middle part of the upper surface. |
| **Fascia lata** | Attaches to the entire length of the lower border, pulling it downward. |

*Mnemonic to remember the muscular origins from the upper surface of the inguinal ligament (from lateral to medial):* **I** **T**hink **C**learly.
*   **I**nternal oblique (lateral 2/3)
*   **T**ransversus abdominis (lateral 1/3)
*   **C**remaster (middle)

### Clinical Anatomy
*   **Differentiating Hernias:** The inguinal ligament is the paramount clinical landmark for distinguishing between types of groin hernias. An inguinal hernia presents *above and medial* to the pubic tubercle and the inguinal ligament, whereas a femoral hernia appears *below and lateral* to the pubic tubercle. 
*   **Meralgia Paraesthetica:** The lateral cutaneous nerve of the thigh passes deep to or sometimes pierces the lateral aspect of the inguinal ligament. Entrapment or compression of this nerve by the ligament leads to tingling, numbness, and pain over the anterolateral aspect of the thigh, a condition known as meralgia paraesthetica.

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
