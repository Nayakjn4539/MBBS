---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 642
---

# Ligamentum Teres Hepatis

> [!warning] Diagram Alert
> Anatomy of the liver showing the falciform ligament and the ligamentum teres hepatis on the inferior visceral surface

#### Embryological Origin
* The ligamentum teres hepatis (also known as the round ligament of the liver) is the fibrous remnant of the obliterated left umbilical vein.
* During fetal development, the umbilical vein is a wide, thin-walled structure that carries oxygenated blood from the placenta directly to the fetus.
* After birth, the umbilical vein remains patent for at least a week, making it a viable site for regular transfusions in newborns suffering from hemolytic diseases. 
* Following this period, the vessel is completely obliterated and replaced by the fibrous cord known as the ligamentum teres of the liver.

#### Anatomical Course and Location
* **Origin:** The ligament originates at the umbilicus and extends upwards and backwards toward the liver.
* **Peritoneal Course:** It travels enclosed within the free posterior margin of the [[falciform ligament]], which is a fold of the ventral mesogastrium bridging the liver to the anterior abdominal wall.
* **Hepatic Course:** Upon reaching the liver, it sits within the fissure for the ligamentum teres located on the inferior (visceral) surface of the organ.
* **Termination:** The fissure and the ligamentum teres pass from the inferior border of the liver directly to the left end of the porta hepatis. 
* **Continuity:** At the porta hepatis, the ligamentum teres joins the left branch of the [[portal vein]]. From this junction, it continues superiorly as the ligamentum venosum (the remnant of the fetal ductus venosus).

#### Structural Relations and Liver Segmentation
* **Surface Anatomy:** The fissure for the ligamentum teres acts as a major dividing landmark on the inferior surface of the liver, dividing the left lobe structurally.
* **Hepatic Segments:** Specifically, the umbilical fissure containing the ligamentum teres separates the left lateral segments (Segments II and III) from the left medial segment (Segment IV).

#### Clinical and Surgical Significance
| Feature | Clinical Implication |
| :--- | :--- |
| **Caput Medusae** | The ligamentum teres is accompanied by small paraumbilical veins within the falciform ligament. In cases of portal hypertension (such as from liver cirrhosis), these veins can re-canalize to form a portosystemic anastomosis, resulting in engorged, tortuous veins radiating from the umbilicus known as *caput medusae*. |
| **Surgical Landmark** | Liver surgeons use the ligamentum teres as a reliable anatomical guide to locate the left branch of the portal vein and the left margin of the porta hepatis during hepatic resections. |
| **Neonatal Access** | Because it remains un-obliterated for about a week post-partum, the umbilical vein can be cannulated for emergency vascular access in the neonate prior to it fibrosing into the ligamentum teres. |

*Mnemonic:*
***L**igamentum **T**eres* is the remnant of the ***L**eft* umbilical vein (as the right umbilical vein regresses early in development).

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
