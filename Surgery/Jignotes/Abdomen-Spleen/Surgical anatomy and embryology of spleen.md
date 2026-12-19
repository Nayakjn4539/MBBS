---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Spleen
up: 326
---

# Surgical Anatomy and Embryology of the Spleen

### Embryology
The spleen develops as condensations of mesoderm within the dorsal mesogastrium during the sixth week of gestation. 
*   **Differentiation:** This condensation divides the dorsal mesogastrium into two specific parts:
    1.  **Anterior part:** Between the stomach and the spleen, forming the gastrosplenic ligament.
    2.  **Posterior part:** Between the spleen and the left kidney, forming the lienorenal ligament (splenorenal ligament).
*   **Rotation:** As the stomach rotates during development, the spleen moves to the left, finally resting in the left hypochondrium.
*   **Congenital Failure:** Failure of the dorsal mesogastrium to fuse with the posterior abdominal wall results in a wandering spleen (floating spleen), characterized by a long pedicle and a risk of torsion.

> [!warning] Diagram Alert
> embryological development showing the dorsal mesogastrium, stomach rotation and formation of splenic ligaments

### Gross Anatomy
The [[spleen]] is a wedge-shaped, purple, soft, and friable organ situated in the left hypochondrium. It lies deep to the 9th, 10th, and 11th ribs, with its long axis corresponding to the 10th rib.

**Harris’s Dictum of Odd Numbers (1, 3, 5, 7, 9, 11):**
*   **1** inch thick.
*   **3** inches broad.
*   **5** inches long.
*   **7** oz in weight (approx. 75–250 g).
*   **9**th to **11**th ribs are its relations.

#### Surfaces and Borders
The spleen has two primary surfaces and borders:
1.  **Diaphragmatic Surface:** Convex and smooth, related to the abdominal surface of the diaphragm, separating it from the left lung, pleura, and the 9th-11th ribs.
2.  **Visceral Surface:** Concave and irregular, presenting impressions for adjacent organs.
3.  **Notched Border:** The superior/anterior border possesses a distinct notch (or notches) near the lateral end. This is clinically significant as it helps distinguish the spleen from an enlarged left kidney or other masses during palpation.

> [!warning] Diagram Alert
> visceral surface of the spleen showing the gastric, renal, colic and pancreatic impressions and the hilum

#### Visceral Relations
The visceral surface relates to several key abdominal structures:
*   **Gastric Impression:** Superiorly, related to the fundus of the stomach.
*   **Renal Impression:** Posteriorly/inferiorly, related to the left kidney.
*   **Colic Impression:** Anteriorly, related to the splenic flexure of the colon.
*   **Pancreatic Impression:** The tail of the [[pancreas]] lies in contact with the splenic hilum within the lienorenal ligament.

### Peritoneal Attachments (Ligaments)
The spleen is almost entirely covered by peritoneum. It is held in position by ligamentous folds formed from the greater omentum. These ligaments are crucial during [[splenectomy]].

| Ligament | Connections | Contents/Surgical Significance |
| :--- | :--- | :--- |
| **Gastrosplenic ligament** | Connects splenic hilum to the greater curvature of the stomach (anterior to hilum). | Contains the short gastric vessels and the left gastroepiploic vessels. |
| **Lienorenal ligament** (Splenorenal) | Connects splenic hilum to the left kidney (posterior to hilum). | Contains the splenic vessels (artery and vein) and the **tail of the pancreas**. Injury to the pancreatic tail during ligation here can cause a pancreatic fistula. |
| **Phrenicocolic ligament** | Folds from the splenic flexure of the colon to the diaphragm. | Acts as a shelf/sustentaculum lienis supporting the lower pole of the spleen. It prevents the spleen from descending vertically during enlargement, forcing it to expand medially towards the right iliac fossa. |

### Vascular Anatomy

#### Arterial Supply
*   **Splenic Artery:** It is the largest branch of the coeliac trunk (coeliac axis). It follows a tortuous course along the upper border of the body and tail of the pancreas.
*   **Segmental Supply:** Upon reaching the hilum, the artery divides into superior and inferior primary branches, which further subdivide into segmental arteries. Because these are end arteries with little anastomosis, the spleen is divided into vascular segments (usually 2 or 3). This segmental arrangement allows for **partial splenectomy** and predisposes the organ to [[splenic infarcts]].

#### Venous Drainage
*   **Splenic Vein:** Formed at the hilum, it runs a straight course behind the pancreas (unlike the tortuous artery).
*   It joins the superior mesenteric vein (SMV) behind the neck of the pancreas to form the portal vein.

> [!warning] Diagram Alert
> celiac trunk branching into splenic artery, its tortuous course over the pancreas, and division at the splenic hilum

### Lymphatic Drainage
The splenic lymphatics drain into the lymph nodes at the hilum (pancreaticosplenic nodes), which subsequently drain to the coeliac lymph nodes.

### Microanatomy (Parenchyma)
The splenic parenchyma is composed of two distinct functional zones:
1.  **White Pulp:** Centrally located lymphatic nodules (Malpighian corpuscles) surrounding a central artery. It contains germinal centers and periarterial lymphatic sheaths (PALS) responsible for immune function (production of [[immunoglobulins]] and antibodies like IgM).
2.  **Red Pulp:** A network of vascular sinusoids and cords (cords of Billroth) containing macrophages. This is the site of blood filtration, "pitting" of RBCs, and removal of senescent erythrocytes.
3.  **Marginal Zone:** The interface between red and white pulp, receiving blood from terminal capillaries. It acts as a filter for the white pulp.

### Splenunculi (Accessory Spleens)
*   **Incidence:** Found in 10–30% of the population.
*   **Location:** Most commonly found at the **splenic hilum**. Other sites include the gastrosplenic ligament, greater omentum, mesentery, or along the splenic vessels and tail of the pancreas.
*   **Clinical Significance:** Failure to remove these during therapeutic splenectomy (e.g., for Idiopathic Thrombocytopenic Purpura) can lead to recurrence of the disease due to hypertrophy of the remaining accessory tissue.

### Splenosis
This condition occurs following traumatic rupture of the spleen, where fragments of splenic tissue implant onto the peritoneum, omentum, or bowel. These implants grow into functional splenic tissue and may be mistaken for tumors or masses on imaging.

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
