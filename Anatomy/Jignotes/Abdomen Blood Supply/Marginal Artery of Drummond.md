---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 628
---

# Marginal Artery of Drummond

### Anatomy of the Marginal Artery of Drummond

**Definition and Overview**
* The **Marginal Artery of Drummond** (also known as the marginal artery of the colon) is an arterial arcade situated along the inner concavity of the colon. 
* It provides a continuous and vital anastomotic channel between the branches of the [[Superior mesenteric artery]] (SMA) supplying the right side of the colon and the [[Inferior mesenteric artery]] (IMA) supplying the left side. 
* It was originally described by von Haller in 1803 and was given its present name by Sudeck in 1907 in honor of the English surgeon Hamilton Drummond.

> [!warning] Diagram Alert
> arterial arcade of the marginal artery of drummond showing its formation from sma and ima branches along the concavity of the colon

**Formation and Tributaries**
The marginal artery is formed by the anastomoses of the main arteries that supply the large intestine. From the proximal to the distal colon, the contributing vessels include:
1. **Ileocolic artery** (Branch of the SMA)
2. **Right colic artery** (Branch of the SMA)
3. **Middle colic artery** (Branch of the SMA)
4. **Left colic artery** (Branch of the IMA)
5. **Sigmoid arteries** (Branches of the IMA)

> **Mnemonic for contributing arteries forming the Marginal Artery:**
> **I** **R**ead **M**y **L**ecture **S**lides
> * **I**leocolic, **R**ight colic, **M**iddle colic, **L**eft colic, **S**igmoid arteries.

**Course and Anatomical Relations**
* The arterial arcade runs parallel to the large intestine at a distance of **2.5 to 3.8 cm** from the bowel wall.
* It is situated closest to the wall of the gut in the regions of the **descending colon and sigmoid colon**.

**Terminal Branches**
* The marginal artery gives rise to terminal straight vessels known as the **[[Vasa recta]]**, which directly supply the wall of the colon.
* These terminal branches are distributed to the intestine as long and short vessels, specifically termed *vasa longa* and *vasa brevia*.
* The long arteries divide into anterior and posterior branches close to the mesocolic taenia, eventually passing to supply opposite surfaces of the gut.

**Clinical and Surgical Anatomy**
| Feature | Clinical Significance |
| :--- | :--- |
| **Collateral Circulation** | The marginal artery acts as a primary collateral pathway that is capable of supplying the colon even in the absence or occlusion of one of the main feeding arterial trunks. This extensive anastomosis is routinely utilized to preserve bowel viability during major colorectal surgeries. |
| **Ischemic Vulnerability** | At the junctional points between the main contributing vessels, there may be significant variations in the competence of the anastomoses. These regions can act as "watershed areas" that are highly susceptible to ischemic colitis during states of low blood flow or systemic hypotension. |
| **Arc of Riolan** | A specific segment of this anastomotic arch that connects the middle colic artery to the left colic artery is distinctly referred to as the Arc of Riolan. |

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
