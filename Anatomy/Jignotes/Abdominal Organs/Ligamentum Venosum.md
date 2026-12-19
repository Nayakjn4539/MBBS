---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 643
---

# Ligamentum Venosum

The ligamentum venosum is a crucial anatomical landmark located on the visceral surface of the [[liver]]. It is the fibrous, obliterated adult remnant of a fetal shunt. 

#### Embryological Basis
During fetal development, oxygenated blood from the placenta travels through the left umbilical vein. To bypass the highly resistant hepatic sinusoids, the blood is shunted directly into the [[inferior vena cava]] (IVC) via a vessel called the ductus venosus. 
*   **Closure:** Shortly after birth, the umbilical cord is clamped, leading to the cessation of blood flow through the umbilical vein and the ductus venosus. 
*   **Obliteration:** The ductus venosus undergoes functional closure within minutes to hours after birth and structural obliteration within a few weeks, transforming into the fibrous cord known as the ligamentum venosum.

#### Anatomical Location and Relations
*   **Position:** It lies deeply within a deep cleft called the *fissure for the ligamentum venosum* on the posterior (visceral) surface of the liver.
*   **Lobar Relations:** The fissure for the ligamentum venosum acts as a distinct anatomical boundary separating the **left lobe** of the liver from the **caudate lobe**.
*   **Vascular Connections:** 
    *   *Inferiorly:* It is continuous with the *ligamentum teres hepatis* (the obliterated left umbilical vein) at the left branch of the [[portal vein]] (near the left extremity of the porta hepatis).
    *   *Superiorly:* It extends upward and to the right to attach directly to the wall of the inferior vena cava as the IVC passes through its groove on the back of the liver.

#### Peritoneal Attachments
The fissure for the ligamentum venosum is not just a groove; it is the site of an important peritoneal attachment.
*   The **two layers of the [[lesser omentum]]** (specifically the hepatogastric ligament) attach to the margins of the fissure for the ligamentum venosum. 
*   From this fissure, the lesser omentum extends down to attach to the lesser curvature of the stomach.

#### Fetal Shunts and Adult Remnants Summary

| Fetal Structure | Adult Remnant | Fetal Function | Anatomical Location in Adult |
| :--- | :--- | :--- | :--- |
| **Ductus Venosus** | Ligamentum Venosum | Shunts oxygenated blood from umbilical vein to IVC | Fissure between left lobe and caudate lobe |
| **Left Umbilical Vein** | Ligamentum Teres Hepatis | Brings oxygenated blood from placenta to fetus | Free margin of the falciform ligament |
| **Ductus Arteriosus** | Ligamentum Arteriosum | Shunts blood from pulmonary trunk to aorta | Between left pulmonary artery and aortic arch |
| **Foramen Ovale** | Fossa Ovalis | Shunts blood from right atrium to left atrium | Interatrial septum of the heart |

#### Clinical Anatomy
*   **Patent Ductus Venosus:** In extremely rare congenital anomalies, the ductus venosus fails to close after birth. This results in a spontaneous portosystemic shunt, where portal blood bypasses the liver and empties directly into the systemic circulation (IVC). This can lead to severe hepatic encephalopathy and liver dysfunction because toxins absorbed from the gut are not detoxified by hepatocytes.
*   **Surgical Landmark:** During liver resections (hepatectomies), the ligamentum venosum and its fissure serve as a vital superficial landmark to identify the boundary between the left lateral segments (Segments II and III) and the caudate lobe (Segment I).

> [!warning] Diagram Alert
> posterior and inferior visceral surface of the liver highlighting the h shaped fissures and the position of the ligamentum venosum

#### Mnemonic
To remember the structures forming the "H-shaped" fissures on the visceral surface of the liver:
**L**azy **L**ions **I**gnore **G**rowling **P**igs
*   **Left** vertical limb: **L**igamentum Venosum (superiorly) & **L**igamentum Teres (inferiorly)
*   **Right** vertical limb: **I**nferior Vena Cava (superiorly) & **G**allbladder (inferiorly)
*   **Crossbar:** **P**orta Hepatis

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
