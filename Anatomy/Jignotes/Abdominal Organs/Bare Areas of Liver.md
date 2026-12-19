---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 636
---

# Bare Areas of Liver

The liver is almost completely covered by visceral peritoneum, but there are specific locations where this peritoneal covering is absent. These regions are directly apposed to surrounding structures (such as the diaphragm or other organs) and are collectively referred to as the bare areas of the liver.

> [!warning] Diagram Alert
> Posterior and inferior surfaces of the liver highlighting the main bare area, coronary ligaments, groove for inferior vena cava, and fossa for the gallbladder

#### The Main "Bare Area"
When anatomists refer to "The Bare Area" (singular), they are typically describing the largest, most prominent non-peritonealized region of the liver.

*   **Location:** Situated on the posterior surface of the right lobe of the liver.
*   **Shape:** It is a large, triangular-shaped area.
*   **Boundaries:**
    *   *Superiorly:* Superior layer of the [[coronary ligament]].
    *   *Inferiorly:* Inferior layer of the coronary ligament.
    *   *Apex (Right):* Right triangular ligament (where the superior and inferior layers of the coronary ligament meet).
    *   *Base (Left):* Groove for the [[inferior vena cava]].
*   **Direct Relations:** Because it lacks a peritoneal covering, the liver tissue in this area is in direct contact with the right half of the respiratory diaphragm, the right suprarenal (adrenal) gland, and the upper pole of the right kidney.

#### Other Bare Areas of the Liver
In addition to the main bare area, there are several other smaller regions on the liver's surface that are completely devoid of peritoneum. 

| Structure | Location | Description |
| :--- | :--- | :--- |
| **Groove for the Inferior Vena Cava** | Posterior surface of the right lobe | A deep depression between the caudate lobe and the main bare area that lodges the IVC. |
| **Fossa for the Gallbladder** | Inferior (visceral) surface of the right lobe | A shallow depression lying to the right of the quadrate lobe where the gallbladder is firmly attached by connective tissue. |
| **Porta Hepatis** | Inferior surface | The deep transverse fissure (hilum) of the liver where the hepatic portal vein, hepatic artery, and hepatic ducts enter and exit. The peritoneal layers reflect off its lips to form the lesser omentum. |
| **Fissure for Ligamentum Venosum** | Posterior surface | The deep cleft separating the caudate lobe from the left lobe, providing attachment for the lesser omentum. |

#### Clinical Significance
*   **Portosystemic Anastomosis:** The main bare area is a significant site of portosystemic anastomosis. Small portal venous twigs in the liver parenchyma anastomose directly with systemic retroperitoneal veins (such as the inferior phrenic veins) across the bare area.
*   **Spread of Infection:** Because the bare area connects directly to the midline extraperitoneal space and the diaphragm, pathological fluid or a liver abscess can spread directly into the extraperitoneal space or even track upwards into the thoracic cavity, bypassing the peritoneal cavity entirely. 
*   **Surgical Mobilization:** To fully mobilize the right lobe of the liver during hepatectomy or liver transplantation, surgeons must sharply divide the coronary and triangular ligaments that bound the bare area.

#### Mnemonic
To remember the structures devoid of peritoneum on the liver, remember: **B**are **F**ellas **G**o **P**laying
*   **B**are Area (The main posterior one)
*   **F**ossa for the gallbladder
*   **G**roove for the Inferior Vena Cava (IVC)
*   **P**orta hepatis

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
