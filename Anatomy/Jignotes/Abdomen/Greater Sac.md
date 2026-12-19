---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 588
---

# Greater Sac

### Overview of the Greater Sac
The greater sac is the primary and larger portion of the peritoneal cavity, extending extensively from the respiratory diaphragm superiorly down into the depths of the pelvic cavity inferiorly. It envelops the majority of the abdominal viscera and forms a complex network of folds, spaces, and gutters. 

The greater sac communicates with the smaller secondary pouch, the lesser sac (omental bursa), solely through a single natural opening called the epiploic foramen (Foramen of Winslow).

### Subdivisions of the Greater Sac
For descriptive and clinical (surgical) purposes, the greater sac is broadly divided into specific compartments by the transverse colon and its associated mesentery, the [[transverse mesocolon]]. 

> [!warning] Diagram Alert
> sagittal section of the abdominal cavity showing the vertical tracing of the peritoneum to illustrate the supracolic and infracolic compartments of the greater sac

#### 1. Supracolic Compartment
Situated above the transverse colon and transverse mesocolon.
*   **Contents:** Stomach, liver, and spleen.
*   **Subdivisions:** The reflection of peritoneum around the liver further divides this compartment into multiple **subphrenic spaces**.
    *   *Right and Left Subphrenic Spaces:* Located between the diaphragm and the anterior/superior surfaces of the liver.
    *   *[[hepatorenal pouch]] (Morrison's Pouch):* The deepest space of the peritoneal cavity in the supine position, lying between the right lobe of the liver and the right kidney. Fluids and inflammatory exudates tend to gravitate here in bedridden patients.

#### 2. Infracolic Compartment
Situated below the transverse colon and transverse mesocolon.
*   **Contents:** Small intestine, ascending colon, and descending colon.
*   **Subdivisions:** The compartment is subdivided into the **right** and **left infracolic spaces** by the obliquely running root of the mesentery of the small intestine.

#### 3. Paracolic Gutters
These are peritoneal depressions or channels situated on the posterior abdominal wall, lying lateral to the ascending and descending colons.
*   **Right Paracolic Gutter:** Runs lateral to the ascending colon. It provides a direct communication pathway between the supracolic compartment (specifically the hepatorenal pouch) and the pelvic cavity inferiorly.
    *   *Clinical Anatomy:* Purulence, bile, or blood from a ruptured gallbladder or perforated duodenal ulcer can run down this gutter and collect in the right iliac fossa, clinically mimicking acute appendicitis.
*   **Left Paracolic Gutter:** Runs lateral to the descending colon. It is partially limited superiorly by the phrenicocolic ligament, preventing easy fluid spread into the left subphrenic space.

#### 4. Pelvic Cavity
The most inferior extension of the greater sac, which dips between the pelvic organs.
*   **In Females:** The peritoneum descends to form the vesicouterine pouch (between the bladder and uterus) and the deep **Pouch of Douglas** (rectouterine pouch) between the rectum and uterus.
*   **In Males:** Forms the rectovesical pouch between the rectum and the urinary bladder.

### Summary of Greater Sac Compartments

| Compartment | Anatomical Boundaries | Major Visceral Contents | Key Clinical Spaces / Gutters |
| :--- | :--- | :--- | :--- |
| **Supracolic** | Above the transverse colon and mesocolon | Liver, stomach, spleen | Right/left subphrenic spaces, Hepatorenal (Morrison's) pouch |
| **Infracolic** | Below the transverse colon and mesocolon | Small intestine, ascending colon, descending colon | Right/left infracolic spaces, Right/left paracolic gutters |
| **Pelvic** | Below the pelvic brim | Rectum, urinary bladder, reproductive organs | Rectovesical pouch (male), Rectouterine/vesicouterine pouches (female) |

### Vertical Tracing of the Peritoneum (Sagittal Section)
To fully understand the limits of the greater sac, one must trace the continuous peritoneal lining vertically:
1.  **Anteriorly:** The parietal peritoneum lines the inner surface of the anterior abdominal wall and the inferior surface of the diaphragm.
2.  **Superiorly:** From the diaphragm, it reflects onto the superior surface of the liver.
3.  **Mid-abdomen:** The peritoneum wraps the liver, meets at the porta hepatis, and descends as the anterior layer of the lesser omentum. It then covers the anterior surface of the stomach.
4.  **Greater Omentum:** From the greater curvature of the stomach, the peritoneum descends downwards like an apron (forming the anterior two layers of the greater omentum), folds back on itself (forming the posterior two layers), and ascends to enclose the transverse colon.
5.  **Posteriorly:** After enclosing the transverse colon, it continues posteriorly as the transverse mesocolon, attaching to the posterior abdominal wall.

> **Mnemonic for Remembering Compartment Contents:**
> *To recall what lies above or below the transverse mesocolon:*
> **S**uperior = **S**tomach, **S**pleen, and **L**iver (*S.S.L.* - Staying Superiorly Located)
> **I**nferior = **I**ntestines (Small and Large) (*I.I.* - Inhabiting Inferiorly)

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
