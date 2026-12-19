---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 625
---

# Superior Mesenteric Artery

### Superior Mesenteric Artery (SMA)

The superior mesenteric artery (SMA) is the principal artery of the midgut, supplying all gastrointestinal derivatives from the distal half of the duodenum to the distal third of the transverse colon. 

#### Origin and Course
*   **Origin:** It arises from the anterior surface of the [[abdominal aorta]] at the level of the lower border of the **L1 vertebra**, approximately 1 cm below the coeliac trunk.
*   **Take-off Angle:** It branches from the aorta at an acute angle (mean 45°, range 38°–60°).
*   **Course:** 
    1.  It runs downwards and to the right, forming a curve with its convexity facing the left.
    2.  It descends posterior to the body of the pancreas and the splenic vein.
    3.  It passes *anterior* to the left renal vein, the uncinate process of the pancreas, and the horizontal (third) part of the duodenum.
    4.  It then enters the root of the mesentery of the small intestine.
*   **Relations:** Throughout its course, it is surrounded by the superior mesenteric plexus of nerves and is accompanied by the superior mesenteric vein, which lies strictly to its right side. Within the mesentery, it crosses anterior to the inferior vena cava, right psoas major, and right ureter.

#### Area of Supply
The SMA supplies the derivatives of the embryological midgut:
*   Lower half of the head of the pancreas and uncinate process.
*   Distal part of the duodenum (below the major duodenal papilla).
*   Jejunum and ileum.
*   Caecum and vermiform appendix.
*   Ascending colon and the right two-thirds of the transverse colon.

#### Branches of the Superior Mesenteric Artery
The SMA gives off five main sets of branches, which can be categorized anatomically by the side from which they originate.

**Branches from the Right Side:**
| Branch | Origin & Course | Area of Supply |
| :--- | :--- | :--- |
| **Inferior Pancreaticoduodenal Artery** | Arises at the upper border of the 3rd part of the duodenum; divides into anterior and posterior branches. | Head of the pancreas and the duodenum (anastomoses with the superior pancreaticoduodenal artery). |
| **Middle Colic Artery** | Enters and passes through the transverse mesocolon; divides into right and left branches. | Right two-thirds of the transverse colon. |
| **Right Colic Artery** | Passes to the right retroperitoneally; divides into ascending and descending branches. | Ascending colon and hepatic flexure (anastomoses with middle and ileocolic arteries). |
| **Ileocolic Artery** | Runs downwards and to the right towards the right iliac fossa; divides into superior and inferior branches. | Terminal ileum, caecum, appendix, and ascending colon. *Gives rise to the appendicular artery.* |

**Branches from the Left Side:**
| Branch | Origin & Course | Area of Supply |
| :--- | :--- | :--- |
| **Jejunal & Ileal Branches** | 12 to 15 branches that pass between the layers of the mesentery. | Both surfaces of the jejunum and ileum. |

##### Arterial Arcades and Vasa Recta
The jejunal and ileal branches unite to form anastomotic loops known as [[arterial arcades]], which give rise to straight terminal arteries called **vasa recta**.
*   **Jejunum:** Features 1 to 2 tiers of arterial arcades with *long*, less numerous vasa recta. 
*   **Ileum:** Features 3 to 5 tiers of complex arterial arcades with *short*, numerous vasa recta.

#### Anatomical Variations
*   **Replaced/Accessory Right Hepatic Artery:** In approximately 15% of individuals, an accessory or replaced right hepatic artery arises from the proximal SMA. It characteristically courses posterior to the hepatic portal vein and ascends posterolateral to the bile duct.

#### Clinical Anatomy
*   **Superior Mesenteric Artery Syndrome:** The third part of the duodenum is positioned between the abdominal aorta posteriorly and the SMA anteriorly. In cases of rapid weight loss (loss of mesenteric fat cushion), the SMA can severely compress the duodenum, leading to high intestinal obstruction.
*   **Nutcracker Syndrome:** The left renal vein is similarly situated in the angle between the abdominal aorta and the SMA. Compression of the left renal vein in this fork causes venous hypertension, potentially leading to varicocele (dilatation of the pampiniform plexus) and hematuria.
*   **Embolism & Mesenteric Ischemia:** The SMA's highly acute take-off angle from the aorta results in less turbulent flow compared to other visceral vessels, making it the most common site for embolic occlusion in the abdomen. Sudden occlusion leads to catastrophic mesenteric ischemia, bowel infarction, and gangrene of the midgut derivatives.

> [!warning] Diagram Alert
> course and branches of the superior mesenteric artery showing its relationship to the pancreas, duodenum, and the arterial arcades of the small intestine

**Mnemonic for the Branches of the SMA:**
"**I**nspect **M**y **R**eally **I**nteresting **J**eans"
*   **I**nferior pancreaticoduodenal artery
*   **M**iddle colic artery
*   **R**ight colic artery
*   **I**leocolic artery
*   **J**ejunal and ileal branches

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
