---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 627
---

# Inferior Mesenteric Artery

### **Inferior Mesenteric Artery (IMA)**

The **Inferior Mesenteric Artery (IMA)** is the primary arterial supply to the embryonic hindgut derivatives. It is the third and smallest of the unpaired ventral splanchnic branches of the [[abdominal aorta]].

#### **Origin and Location**
*   **Origin:** Arises from the anterior (or left anterolateral) aspect of the abdominal aorta.
*   **Level:** Originates at the level of the **third lumbar vertebra (L3)**, approximately 3 to 4 cm above the aortic bifurcation.
*   **Anterior Relation:** It arises behind the inferior border of the horizontal (third) part of the duodenum.

#### **Course and Termination**
*   **Course:** It runs downwards and to the left, lying retroperitoneally (behind the peritoneum) on the posterior abdominal wall.
*   As it descends, it crosses the common iliac artery medial to the left ureter.
*   **Termination:** At the pelvic brim, the IMA continues into the sigmoid mesocolon and changes its name to the [[superior rectal artery]], representing its terminal branch.

> [!warning] Diagram Alert
> Course, branches, and distribution of the inferior mesenteric artery

#### **Area of Distribution**
The IMA supplies the anatomical structures that develop from the embryonic hindgut and the posterior part of the cloaca (the anorectal canal). This extensive distribution includes:
1.  The distal one-third of the transverse colon
2.  The descending colon
3.  The [[sigmoid colon]]
4.  The rectum
5.  The upper part of the anal canal (specifically, above the anal valves/pectinate line)

#### **Branches of the Inferior Mesenteric Artery**
The IMA gives off three main sets of branches. 

| Branch | Course and Features | Area Supplied |
| :--- | :--- | :--- |
| **Left Colic Artery** | The first branch to arise. It runs upwards and to the left, dividing into **ascending** and **descending** branches. The ascending branch enters the transverse mesocolon to anastomose with the middle colic artery. The descending branch anastomoses with the highest sigmoid artery. | Left one-third of the transverse colon and the descending colon. |
| **Sigmoid Arteries** | Consists of 2 to 4 branches that pass downwards and to the left. The lowest branch anastomoses with the superior rectal artery. | Descending colon and sigmoid colon. |
| **Superior Rectal Artery** | The direct terminal continuation of the IMA after it crosses the pelvic brim. It divides into right and left branches to descend deep into the pelvis. | Muscles and mucous membrane of the rectum and the upper part of the anal canal. |

#### **Important Anastomoses**
*   **[[Marginal artery of Drummond]]**: The ascending branch of the left colic artery anastomoses with the middle colic artery (a branch of the superior mesenteric artery), and the descending branch anastomoses with the sigmoid arteries. These linkages form a continuous arterial arcade along the inner (mesenteric) border of the colon known as the marginal artery, which ensures collateral blood supply between the midgut and hindgut territories.
*   ***Arc of Riolan***: Occasionally, a branch from the left colic artery ascends in the mesentery to directly anastomose with a descending branch of the middle colic artery, establishing an important collateral pathway known as the arc of Riolan.

#### **Mnemonic**
To easily remember the branches of the Inferior Mesenteric Artery, remember:
**L**ittle **S**igmund **R**ests
*   **L** = **L**eft colic artery
*   **S** = **S**igmoid arteries
*   **R** = Superior **R**ectal artery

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
