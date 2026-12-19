---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 622
---

# Arterial Arcades

### Origin and Formation of Arterial Arcades

The arterial arcades of the abdomen are a prominent anastomotic network providing blood supply to the [[Jejunum]] and [[Ileum]].

- **Source Vessel:** 12 to 15 jejunal and ileal branches arise from the left side of the [[Superior mesenteric artery]].
- **Course:** These branches travel between the layers of the [[Mesentery]] to reach the small intestine.
- **Formation of Arcades:** As they course towards the gut, these branches bifurcate and unite with adjacent branches to form a series of anastomosing loops known as **arterial arcades**.
- **Terminal Branches:** From the most distal or terminal arcades, straight arteries known as [[Vasa recta]] arise and pass directly to the gut wall.

> [!warning] Diagram Alert
> Comparison of arterial arcades and vasa recta branching patterns between the jejunum and ileum

### Distribution at the Gut Wall

The _vasa recta_ have a very specific pattern of distribution once they reach the intestinal wall:

- Successive straight arteries are distributed alternately to opposite surfaces of the gut tube.
- **Clinical Importance:** The neighboring _vasa recta_ do not anastomose with one another within the gut wall. Because they function as functional end-arteries, any blockage or occlusion of a _vasa recta_ can lead to localized ischemia and necrosis (gangrene) of that specific segment of the bowel.

### Anatomical Differences: Jejunum vs. Ileum

The configuration of the arterial arcades and _vasa recta_ is a primary anatomical landmark used by surgeons to differentiate between the proximal (jejunum) and distal (ileum) segments of the small intestine during laparotomy.

| Feature                              | Jejunum                                                                                                        | Ileum                                                                         |
| :----------------------------------- | :------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------- |
| **Arterial Arcades**                 | Relatively few in number; typically **1 to 3 tiers** (single or double loops).                                 | More numerous and complex; typically **2 to 6 tiers** (multiple loops).       |
| **_Vasa Recta_ (Straight Arteries)** | **Longer** and less numerous.                                                                                  | **Shorter** and more numerous.                                                |
| **Vascularity of Wall**              | Thicker, denser, and more vascular.                                                                            | Thinner and less vascular.                                                    |
| **Mesenteric Fat**                   | Less fat near the intestinal border, making the arcades and _vasa recta_ easily visible (translucent windows). | More fat extending all the way to the intestinal wall, obscuring the arcades. |

### Mnemonic for Quick Recall

To remember the differences in the vascular pattern between the two segments of the small intestine, use this simple mnemonic:

> **J-L-F** and **I-S-M**
>
> - **J**ejunum: **L**onger vasa recta, **F**ewer arcades.
> - **I**leum: **S**horter vasa recta, **M**ore arcades.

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
