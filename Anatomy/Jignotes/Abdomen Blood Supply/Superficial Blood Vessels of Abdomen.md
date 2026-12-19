---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 614
---

# Superficial Blood Vessels of Abdomen

The superficial blood vessels of the anterior abdominal wall course through the [[Superficial fascia]], specifically located between the superficial fatty layer (fascia of Camper) and the deep membranous layer (fascia of Scarpa). These vessels are highly significant for surgical incisions, flap reconstructions, and as collateral circulatory pathways during venous obstruction.

> [!warning] Diagram Alert
> Superficial blood vessels of the anterior abdominal wall highlighting the superficial epigastric, circumflex iliac, and external pudendal vessels along with the thoracoepigastric vein and caput medusae

#### Superficial Arteries
The lower part of the anterior abdominal wall receives its superficial arterial supply primarily from three branches of the [[Femoral artery]] that emerge just below the inguinal ligament and ascend upward into the abdominal wall. 

*   **Superficial Epigastric Artery:** Ascends diagonally toward the umbilicus in the superficial fascia. It anastomoses with branches of the superior and inferior epigastric arteries.
*   **Superficial Circumflex Iliac Artery:** Runs laterally, parallel to the inguinal ligament, toward the anterior superior iliac spine (ASIS) and the iliac crest.
*   **Superficial External Pudendal Artery:** Courses medially to supply the skin of the external genitalia and the lower medial abdominal wall.

> **Mnemonic:** To remember the three superficial branches of the femoral artery supplying the lower abdomen and groin, remember **"Super Cats Purr"**:
> *   **Super**ficial Epigastric
> *   **C**ircumflex Iliac (Superficial)
> *   **P**udendal (Superficial External)

#### Superficial Veins
The superficial veins of the abdominal wall closely accompany their corresponding arteries and form a vast anastomotic network. 

*   **Venous Drainage by Region:**
    *   **Below the Umbilicus:** Blood drains downwards into the superficial epigastric, superficial circumflex iliac, and superficial external pudendal veins, which empty into the Great saphenous vein and subsequently the femoral vein.
    *   **Above the Umbilicus:** Blood drains upwards into the lateral thoracic vein (which empties into the axillary vein) and the internal thoracic veins.
*   **Thoracoepigastric Vein:** A vital longitudinal venous channel on the lateral aspect of the trunk that connects the superficial epigastric vein (below) to the lateral thoracic vein (above).
*   **Paraumbilical Veins:** Small veins running along the ligamentum teres that connect the superficial venous network around the umbilicus to the portal vein in the liver.

#### Summary of Superficial Abdominal Vasculature

| Vessel Type | Name | Origin / Drainage | Region Supplied / Drained |
| :--- | :--- | :--- | :--- |
| **Artery** | Superficial Epigastric | Femoral artery | Lower central abdominal wall toward the umbilicus |
| **Artery** | Superficial Circumflex Iliac | Femoral artery | Lower lateral abdominal wall toward the iliac crest |
| **Artery** | Superficial External Pudendal | Femoral artery | Lower medial abdominal wall and external genitalia |
| **Vein** | Superficial Epigastric / Circumflex Iliac / Pudendal | Drain into the Great Saphenous Vein | Lower abdominal wall below the umbilicus |
| **Vein** | Thoracoepigastric | Connects superficial epigastric to lateral thoracic vein | Lateral abdominal wall; acts as a major collateral shunt |
| **Vein** | Paraumbilical | Drain into the Portal Vein | Area around the umbilicus |

#### Clinical Anatomy

**1. Portosystemic (Portocaval) Anastomosis & Caput Medusae**
*   The umbilicus is a major site for portosystemic anastomosis. Here, the paraumbilical veins (portal system) anastomose with the superficial veins of the abdominal wall (systemic system: superior and inferior epigastric, superficial epigastric veins).
*   In cases of **portal hypertension** (e.g., liver cirrhosis), these anastomotic channels engorge and dilate, radiating outward from the umbilicus to form a clinical sign known as **caput medusae** (head of Medusa). 

**2. Vena Caval Obstruction**
The superficial veins act as crucial collateral channels when the superior vena cava (SVC) or inferior vena cava (IVC) is obstructed.
*   **IVC Blockage:** Venous blood from the lower limbs cannot enter the heart via the IVC. Blood flow reverses and travels *upward* through the collateral superficial veins: from the external iliac -> femoral -> great saphenous -> **superficial epigastric vein** -> **thoracoepigastric vein** -> lateral thoracic vein -> axillary vein -> subclavian vein -> SVC -> Heart. 
*   **SVC Blockage:** Blood from the upper body flows *downward* through the thoracoepigastric and superficial epigastric veins to reach the IVC.

**3. Watershed Line**
*   The horizontal plane passing through the umbilicus acts as a venous watershed line. Normally, blood in the superficial veins above the umbilicus flows upward, and blood below the umbilicus flows downward. This barrier is bypassed during caval obstructions.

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
