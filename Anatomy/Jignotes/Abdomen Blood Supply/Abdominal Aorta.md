---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 630
---

# Abdominal Aorta

#### Origin, Course, and Termination
*   **Origin:** Begins at the aortic hiatus of the thoracoabdominal diaphragm, corresponding to the lower border of the **T12 vertebra**.
*   **Course:** Descends vertically in front of the lumbar vertebral column, lying slightly to the left of the median plane. The mean adult diameter is roughly 19–21 mm in males and 16–18 mm in females, progressively tapering from proximal to distal. 
*   **Termination:** Bifurcates into the right and left common iliac arteries at the level of the lower part of the body of the **L4 vertebra** (approximately 1.25 cm to the left of the median plane, and just below the umbilicus).
*   **Surface Marking:** Represented by two parallel lines 2 cm apart, extending from 2.5 cm above the transpyloric plane (median plane) down to 1.2 cm below and left of the umbilicus (L4 level).

> [!warning] Diagram Alert
> course and branches of the abdominal aorta from T12 to L4

#### Anatomical Relations
The abdominal aorta has vital relations as it descends through the retroperitoneal space:

*   **Anterior Relations (from superior to inferior):**
    *   [[Coeliac trunk]] and associated coeliac/aortic plexuses.
    *   Body of the pancreas (with the splenic vein embedded in its posterior surface).
    *   Horizontal (third) part of the duodenum.
    *   Root of the mesentery.
    *   Coils of the small intestine.
*   **Posterior Relations:**
    *   Bodies of the upper four lumbar vertebrae (L1–L4) and their intervening intervertebral discs.
    *   Anterior longitudinal ligament.
*   **Relations to the Right:**
    *   [[Inferior vena cava]] (runs parallel and closely applied).
    *   Right crus of the diaphragm.
    *   Cisterna chyli and the origin of the azygos vein (in the upper part).
*   **Relations to the Left:**
    *   Left crus of the diaphragm and left coeliac ganglion.
    *   Ascending (fourth) part of the duodenum and duodenojejunal flexure.
    *   Sympathetic trunk.
    *   Inferior mesenteric vein.

#### Branches of the Abdominal Aorta
The branches can be classified into four distinct groups based on their anatomical origin and target tissues: ventral (unpaired visceral), lateral (paired visceral), dorsal (parietal), and terminal.

| Group | Artery/Branches | Vertebral Level | Distribution |
| :--- | :--- | :--- | :--- |
| **Ventral (Unpaired)** | **Coeliac trunk** | T12 (lower border) | Foregut derivatives (liver, stomach, spleen, superior duodenum, pancreas) |
| | **[[Superior mesenteric artery]]** | L1 (lower border) | Midgut derivatives (distal duodenum to proximal 2/3 of transverse colon) |
| | **Inferior mesenteric artery** | L3 | Hindgut derivatives (distal 1/3 of transverse colon to upper anal canal) |
| **Lateral (Paired)** | **Middle suprarenal arteries** | L1 | Suprarenal (adrenal) glands |
| | **Renal arteries** | L1 - L2 | Kidneys |
| | **Gonadal arteries** (Testicular/Ovarian) | L2 | Testes or Ovaries |
| **Dorsal (Parietal)** | **Inferior phrenic arteries** | T12 (just below hiatus) | Inferior surface of the diaphragm |
| | **Lumbar arteries** (4 pairs) | L1 - L4 | Posterior abdominal wall and spinal cord |
| | **Median sacral artery** (Unpaired) | L4 (at bifurcation) | Posterior pelvic wall, sacrum, and coccyx |
| **Terminal** | **Common iliac arteries** (L & R) | L4 | Pelvis and lower limbs |

> **Mnemonic for the Anterior and Lateral Branches (Top to Bottom):**
> **C**razy **S**tudents **M**ake **R**eally **G**ood **I**nterns
> **C**oeliac trunk -> **S**uperior mesenteric -> **M**iddle suprarenal -> **R**enal -> **G**onadal -> **I**nferior mesenteric 

#### Clinical Anatomy
*   **Abdominal aortic aneurysm (AAA):** An abnormal, localized dilation of the aorta. Approximately 80% of AAAs occur *infrarenally* (below the origin of the renal arteries). Aneurysms >5.5 cm in males and >5.0 cm in females carry a high risk of spontaneous, fatal rupture and require elective surgical or endovascular repair.
*   **Aortic Pulsations:** Due to the forward convexity of the lumbar vertebral column, normal aortic pulsations can be distinctly palpated in the region of the umbilicus, particularly in thin individuals. Exaggerated, expansile pulsations may suggest an aneurysm.
*   **Aortocaval Fistula:** Because of the intimate right-sided relationship with the inferior vena cava, severe aneurysmal disease or penetrating trauma can result in a rare but life-threatening fistula between the two great vessels.
*   **Nutcracker Syndrome:** The left renal vein passes *anterior* to the abdominal aorta and *posterior* to the superior mesenteric artery. It can be compressed between these two vessels, leading to left-sided varicocele or hematuria.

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
