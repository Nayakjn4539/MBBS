---
status: Done
tags: []
subject: Surgery
topic: Abdomen-Mesentry
up: 278
---
# Development of Mesentery and Peritoneum
### Embryological Origin and Formation
The development of the mesentery and peritoneum is a complex process central to understanding abdominal surgery and anatomy.
*   **Initial Structure:** Early in development, the human abdomen consists of a body wall and an enclosed space known as the coelom.
*   **Partitioning:** A partition, which becomes the mesentery, subdivides this cavity into left-sided and right-sided spaces.
*   **Cellular Composition:** The developing mesentery comprises two distinct components:
    1.  **Cell Body:** This is the mesodermal mesentery.
    2.  **Lining:** A sheet of mesothelial cells lines the cell body on either side.

### Connection and Separation Process
The relationship between the mesentery and the abdominal wall evolves through specific stages:
1.  **Continuity:** Initially, the cell body of the mesentery is continuous with the posterior abdominal wall. The mesothelial covering of the mesentery is continuous with the lining of the inner surface of the posterior abdominal wall.
2.  **Separation:** As development progresses, the cell body of the mesentery separates from the posterior abdominal wall but remains in close contact with it. This stage forms the Toldt's fascia^[Rather than tearing or dissolving, a distinct, slippery surgical plane develops between the core of the mesentery and the core of the posterior abdominal wall. This is known as the **mesofascial interface** (or _Toldt's fascia_)](**Mesofascial Interface**)
3.  **Mesothelial Continuity:** Crucially, even after the cell body separates, the surface mesothelium of the mesentery remains in continuity with the mesothelium of the posterior abdominal wall.

> [!warning] Diagram Alert
> Cross-section of the embryonic abdomen showing the mesentery separating from the posterior abdominal wall while maintaining mesothelial continuity
![Mesentery separating from posterior abdominal wall](https://i.pinimg.com/1200x/61/da/ec/61daec685b5b4baef0616a6bb39b5308.jpg)

![[Development of Mesentery#Origin and Formation]]
### The Mesenteric Model of Abdominal Anatomy
Modern surgical anatomy has shifted from the traditional "peritoneal model" to the "mesenteric model" based on these developmental observations.
*   **Concept:** This model matches developmental observations with clinical findings *in vivo* and radiological depictions.
*   **Domains:** The abdomen is viewed as an interaction between two distinct domains:
    *   **Mesenteric domain**
    *   **Non-mesenteric domain**
*   **Surgical Relevance:** Understanding the anatomical relationships between these domains provides a "roadmap" for performing safe and optimal abdominal surgery (e.g., total mesorectal excision or colonic mobilisation). It establishes the anatomical context for surgical diseases arising in the abdomen and pelvis.

### Surgical Anatomy of the Mature Small Bowel Mesentery
The macroscopic anatomy of the adult mesentery is a direct result of the developmental fusion and rotation processes.
**General Features:**
*   **Function:** It suspends the small intestine from the posterior abdominal wall.
*   **Contents:** It contains [[blood vessels]] (branches of the superior mesenteric artery and superior mesenteric vein), lymphatics, and fat.

**Root of the Mesentery (Radix Mesenterii):**
The attachment of the mesentery to the posterior wall is oblique.

| Feature         | Description                                                                                                   |
| :-------------- | :------------------------------------------------------------------------------------------------------------ |
| **Origin**      | L2 vertebra on the left side at the duodenojejunal junction.                                                  |
| **Termination** | Right sacroiliac joint at the ileocaecal junction.                                                            |
| **Length**      | Approximately **15 cm** (6 inches) at the root.                                                               |
| **Expansion**   | Spreads like a wide fan to reach the small bowel wall, becoming **5–6 meters** long at the intestinal border. |

**Structures Crossed by the Root of the Mesentery:**
As the root runs obliquely downwards and to the right, it crosses several vital retroperitoneal structures:
1.  Duodenum (Third part)
2.  Aorta
3.  Inferior Vena Cava (IVC)
4.  Right ureter
5.  Right psoas major muscle
6.  Right gonadal vein

> **Mnemonic for Structures Crossed by Mesentery Root:**
> **D**uchess **A**ria **I**nvited **U**nique **P**eople to **G**ather
> *   **D**uodenum
> *   **A**orta
> *   **I**VC
> *   **U**reter (Right)
> *   **P**soas major (Right)
> *   **G**onadal vessels (Right)

### Developmental Anomalies

**Wandering Spleen**
*   **Pathology:** This condition occurs due to the failure of the dorsal mesogastrium to fuse with the posterior abdominal wall during development.
*   **Result:** The [[spleen]] is not fixed in its normal position and possesses a long splenic pedicle.
*   **Risks:** The spleen is prone to torsion and recurrent ischaemia.
*   **Diagnosis:** Confirmed via [[Computed Tomographyscan|CT scan]].
*   **Treatment:**
    *   **Splenopexy**: If no ischaemia is present.
    *   **[[Splenectomy]]**: If ischaemia is confirmed (absence of perfusion on CT).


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
