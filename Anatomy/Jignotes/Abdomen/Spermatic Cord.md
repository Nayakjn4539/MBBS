---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 578
---

# Spermatic Cord

### Definition and Course
The spermatic cord is a collection of structures that pass through the abdominal wall to connect the abdominopelvic cavity with the testis. It begins at the deep inguinal ring (an opening in the fascia transversalis), passes obliquely through the [[inguinal canal]], exits via the superficial inguinal ring, and descends into the scrotum to attach to the posterior border of the testis.

> [!warning] Diagram Alert
> transverse section of the spermatic cord showing its three fascial coverings and internal contents like the ductus deferens and pampiniform plexus

### Coverings of the Spermatic Cord
As the structures of the spermatic cord pass through the anterior abdominal wall, they acquire three fascial coverings derived from the abdominal wall layers. 

| Spermatic Cord Covering | Origin from Abdominal Wall |
| :--- | :--- |
| **External spermatic fascia** | Aponeurosis of the external oblique muscle |
| **Cremasteric fascia and muscle** | Internal oblique muscle |
| **Internal spermatic fascia** | Fascia transversalis |

*Note: The transversus abdominis muscle does not contribute to the coverings of the spermatic cord.*

### Contents of the Spermatic Cord
The contents of the spermatic cord are best remembered using the **"3-3-3" Rule**.

**Mnemonic: "3-3-3"**
There are **3 Arteries**, **3 Nerves**, and **3 Other things** inside the spermatic cord!

| Category | Structures | Description/Function |
| :--- | :--- | :--- |
| **3 Arteries** | Testicular artery | Branch of the abdominal aorta; supplies the testis and epididymis. |
| | Artery to the ductus deferens | Branch of the superior vesical artery. |
| | Cremasteric artery | Branch of the inferior epigastric artery; supplies the cremasteric fascia and muscle. |
| **3 Nerves** | Genital branch of genitofemoral nerve | Supplies the cremaster muscle (efferent limb of the cremasteric reflex). |
| | Ilioinguinal nerve | Lies just outside the spermatic fascia but travels with the cord through the inguinal canal. |
| | Autonomic nerves | Sympathetic nerve fibers running alongside the testicular artery and ductus deferens. |
| **3 Other Things** | ductus deferens (Vas deferens) | Thick-walled muscular tube that transports spermatozoa from the epididymis to the ejaculatory duct. |
| | pampiniform plexus of veins | A venous network that absorbs heat from the arterial blood, cooling it before it enters the testis. |
| | Remains of processus vaginalis | A fibrous remnant of the peritoneal outpouching that guided testicular descent. |

### Clinical Anatomy

*   **Varicocele**: This is an abnormal dilation and tortuosity of the pampiniform plexus of veins, presenting clinically as a "bag of worms" on palpation. It is significantly more common on the left side because the left testicular vein drains into the left renal vein at a right angle, whereas the right testicular vein drains directly into the inferior vena cava at an acute angle.
*   **Vasectomy**: A common minor surgical procedure for male sterilization. A small incision is made in the upper part of the scrotum to access the spermatic cord, and a short segment of the ductus deferens is excised and ligated to prevent the passage of sperm.
*   **Indirect Inguinal Hernia**: A condition where a protruding peritoneal sac (and sometimes abdominal viscera) enters the deep inguinal ring and passes through the inguinal canal within the coverings of the spermatic cord. If large enough, it can descend all the way into the scrotum.
*   **Cremasteric Reflex**: Stroking the medial aspect of the upper thigh elicits contraction of the cremaster muscle, pulling the testis upwards. The afferent limb is carried by the femoral branch of the genitofemoral nerve (or ilioinguinal nerve), and the efferent limb is carried by the genital branch of the genitofemoral nerve (L1, L2).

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
