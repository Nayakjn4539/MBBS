---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 594
---
# Lesser Sac

### Lesser Sac (Omental Bursa)

The **Lesser Sac**, also known as the omental bursa, is a large, irregularly shaped recess of the peritoneal cavity situated behind the stomach, the lesser omentum, and the caudate lobe of the liver. It is a closed space on all sides except at its right upper border, where it freely communicates with the greater sac through the epiploic foramen (Foramen of Winslow).

> [!warning] Diagram Alert
> sagittal section of the abdomen showing the boundaries and recesses of the lesser sac

#### Boundaries of the Lesser Sac
The lesser sac is formed dynamically due to the clockwise rotation of the stomach and the differential growth of the mesenteries during embryonic development. 

| Wall/Margin | Anatomical Structures Forming the Boundary |
| :--- | :--- |
| **Anterior Wall** | Peritoneum covering the caudate lobe of the liver, the [[lesser omentum]], the peritoneum over the posterior wall of the stomach, and the anterior two layers (1st and 2nd layers) of the [[greater omentum]]. |
| **Posterior Wall** | Parietal peritoneum covering the left kidney, left suprarenal gland, pancreas, transverse mesocolon, and the posterior two layers (3rd and 4th layers) of the greater omentum. |
| **Superior Margin** | Reflection of peritoneum from the diaphragm to the liver. |
| **Inferior Margin** | Fusion of the 2nd and 3rd layers of the greater omentum (obliterating the most inferior aspect of the sac in adults, except for a small 2.5 cm space below the greater curvature). |

#### Subdivisions and Recesses
The lesser sac features several distinct recesses or extensions:
*   **Superior recess:** An upward extension behind the liver and on the right side of the esophagus.
*   **Inferior recess:** A downward extension located between the layers of the greater omentum (often obliterated in adults).
*   **Splenic recess:** A leftward lateral extension located between the gastrosplenic and lienorenal ligaments.
*   **Vestibule:** The narrowest part of the lesser sac lying immediately behind the lesser omentum and adjacent to the epiploic foramen.

#### Epiploic Foramen (Foramen of Winslow)
This is the sole natural communication pathway between the lesser sac and the greater sac. 

| Direction | Boundary Structures |
| :--- | :--- |
| **Anteriorly** | Right free margin of the lesser omentum (containing the portal vein, proper hepatic artery, and bile duct). |
| **Posteriorly** | Inferior vena cava, right suprarenal gland, and T12 vertebra. |
| **Superiorly** | Caudate process of the liver. |
| **Inferiorly** | First part of the duodenum and horizontal part of the hepatic artery. |

> **Mnemonic for Boundaries of Epiploic Foramen:**
> **P**lease **I**nclude **A**ll **P**atients **S**o **C**are **I**s **D**elivered!
> *   **P**osterior = **I**VC
> *   **A**nterior = **P**ortal triad (in free margin of lesser omentum)
> *   **S**uperior = **C**audate process of liver
> *   **I**nferior = **D**uodenum (1st part)

#### Embryological Development
*   The lesser sac originates from the **right pneumoenteric recess** within the dorsal mesogastrium. 
*   During the clockwise rotation of the midgut and stomach, the left pneumoenteric recess disappears, while the right pneumoenteric recess is pulled behind the stomach to form the expansive omental bursa. 
*   A cranial extension of this right pneumoenteric recess pushes above the diaphragm to form the infracardiac bursa.

#### Clinical Anatomy
*   **Posterior Gastric Ulcer Perforation:** When a gastric ulcer on the posterior wall of the stomach perforates, the highly acidic and corrosive gastric contents leak directly into the lesser sac. The fluid can then pass through the epiploic foramen and collect in the hepatorenal pouch (Morrison's pouch). 
*   **Abscess and Drainage:** If the epiploic foramen becomes sealed off by inflammatory adhesions (a common occurrence in peritonitis), the lesser sac becomes a closed, distended abscess cavity. This isolated fluid collection can be surgically drained by passing a tube through the lesser omentum.
*   **Internal Herniation:** Loops of the small intestine can rarely herniate through the epiploic foramen into the lesser sac, leading to a strangulated internal hernia.
*   **Pancreatic Pseudocysts:** Because the pancreas forms the posterior bed of the lesser sac, severe pancreatitis can lead to the massive accumulation of fluid and inflammatory exudate that fills and drastically expands the lesser sac, forming a pancreatic pseudocyst.

---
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
