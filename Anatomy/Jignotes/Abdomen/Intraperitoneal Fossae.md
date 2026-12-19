---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 589
---

# Intraperitoneal Fossae

### Overview of Intraperitoneal Fossae

Intraperitoneal fossae (or peritoneal recesses) are small pockets or pouches within the Peritoneal cavity formed by small, often inconstant, folds of peritoneum. They predominantly occur at transitional zones between the absorbed and unabsorbed parts of the mesentery during embryological development. While mostly obliterated in adults, they can persist and act as potential sites for bowel entrapment. 

### Major Peritoneal Fossae and Spaces

#### 1. Lesser Sac (Omental bursa)
*   **Description:** The largest recess of the peritoneal cavity, situated posterior to the stomach, lesser omentum, and the caudate lobe of the liver. 
*   **Communication:** It is a completely closed sac except at its upper right border, where it communicates with the greater sac via the epiploic foramen (Foramen of Winslow). 

#### 2. Subphrenic Spaces
*   **Description:** Intraperitoneal spaces located immediately below the thoracoabdominal diaphragm and in relation to the liver. 
*   **Divisions:** Divided into right and left anterior spaces, and right and left posterior spaces by the peritoneal reflections (e.g., falciform ligament, coronary ligaments). 

#### 3. [[Hepatorenal pouch]] (Morrison's Pouch)
*   **Description:** The intraperitoneal space located between the posterior surface of the liver (anteriorly) and the right kidney and hepatic flexure (posteriorly).
*   **Significance:** It is the most dependent (deepest) space of the abdominal cavity when a person is in the supine position, making it a primary site for the gravitational collection of fluid, pus, or blood.

#### 4. Pelvic Pouches
*   **Rectouterine Pouch (Pouch of Douglas):** Located between the rectum posteriorly and the uterus and posterior fornix of the vagina anteriorly. It is the deepest or most dependent part of the peritoneal cavity in the sitting or standing position, lying approximately 5.5 cm from the skin of the perineum. 
*   **Rectovesical Pouch:** The equivalent dependent peritoneal pouch in males, situated between the rectum and the urinary bladder.

> [!warning] Diagram Alert
> anatomical locations of various intraperitoneal fossae and peritoneal recesses in the abdominal cavity

### Minor Peritoneal Recesses (Transitional Zones)

These smaller recesses are clinically significant primarily as potential sites for internal herniation. 

| Group | Specific Recesses | Anatomical Landmarks & Relations |
| :--- | :--- | :--- |
| **Duodenal Recesses** | Superior duodenal, Inferior duodenal, Paraduodenal, Retroduodenal | Located around the duodenojejunal flexure. The **paraduodenal recess** is clinically critical because the inferior mesenteric vein runs in the paraduodenal fold forming its boundary. |
| **Caecal Recesses** | Superior ileocaecal, Inferior ileocaecal, Retrocaecal | Located around the ileocaecal junction and behind the caecum. The retrocaecal recess often houses the vermiform appendix. |
| **Intersigmoid Recess** | Intersigmoid fossa | Located behind the apex of the inverted 'V' shaped root of the sigmoid mesocolon. The left ureter lies immediately deep to the apex of this recess. |

### Clinical Anatomy

#### Internal Hernias
*   Sometimes a loop of intestine enters one of these fossae or recesses (most commonly the epiploic foramen or the paraduodenal recesses) but cannot spontaneously return. 
*   This condition is known as an Internal hernia. It can rapidly lead to bowel obstruction and strangulation (necrosis due to compromised arterial supply) requiring emergency surgical intervention. 
*   **Surgical Caution:** During the reduction of a paraduodenal hernia, the surgeon must be highly cautious not to injure the inferior mesenteric vein coursing through the paraduodenal fold.

#### Fluid Collection and Abscess Formation
*   **Subphrenic Abscess:** Pus can collect in the subphrenic spaces forming an abscess, which may cause referred pain to the shoulder due to diaphragmatic irritation (phrenic nerve, C3-C5).
*   **Pelvic Abscess:** Inflammatory exudates or pus frequently gravitate to the Pouch of Douglas in females. This can be surgically drained via a posterior colpotomy (an incision through the posterior vaginal fornix). 

*Mnemonic for fluid accumulation based on posture:*
**S**upine seeks **S**ubhepatic (Morrison’s pouch is dependent).
**S**itting seeks **S**outh (Pouch of Douglas is dependent).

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
